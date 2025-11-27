# MIDI2Score — Doc2Vec + Ridge & MIDI2ScoreTransformer

MIDI를 10초 청크로 나눈 뒤 두 가지 백엔드로 연주 품질 점수를 추정하는 프로젝트입니다.

* **Doc2Vec + Ridge(NumPy)**: 토큰 시퀀스를 Doc2Vec 임베딩으로 바꾼 뒤, 안정형 Ridge 회귀로
  청크 단위 **note / dynamic / pedal** 점수와 트랙 평균을 예측
* **MIDI2ScoreTransformer**: 동일한 토큰 시퀀스를 **Transformer Encoder**에 넣어
  동일한 3개 스코어를 직접 회귀하는 경량 Transformer 버전

현재 `articulation`, `accent`는 두 백엔드 모두에서 **상수 0.5**로만 출력하고,
필요하면 나중에 확장할 수 있도록 자리만 확보해 둔 상태입니다.

> ⚠️ 연구/프로토타입용 코드입니다. MIDI 파싱·스코어링 규칙이 간단하고
> 사용한 예제 데이터도 매우 작기 때문에, 수치 자체를 절대적인 지표로 보기는 어렵습니다.

---

## 폴더 구조

```text
MIDI2Score/
├─ Midi2Vec.ipynb                      # 공통 전처리 + Doc2Vec/Ridge 파이프라인 노트북
├─ requirements.txt                    # (옵션) 환경 스냅샷
├─ input_data/                         # 원본 MIDI/CSV 보관(스캔 제외 대상)
│  ├─ bach_note_target.midi
│  ├─ bach_pedal_target.mid
│  ├─ bach_dynamic_bad1.midi
│  ├─ bach_dynamic_perfect1.midi
│  ├─ bach_note_bad1.midi
│  ├─ bach_note_perfect1.midi
│  ├─ bach_pedal_bad.midi
│  └─ bach_pedal_perfect.midi
├─ data/
│  ├─ labels.csv                       # (생성/병합) 라벨
│  └─ midi_raw/                        # (생성) 학습/예측용 candidate만 복사
│     ├─ bach_dynamic_bad1.midi
│     ├─ bach_dynamic_perfect1.midi
│     ├─ bach_note_bad1.midi
│     ├─ bach_note_perfect1.midi
│     ├─ bach_pedal_bad.midi
│     └─ bach_pedal_perfect.midi
├─ work/
│  ├─ sanitized_midi/                  # (생성) mido로 복구 저장된 MIDI
│  ├─ corpus.parquet                   # (생성) 청크 토큰 코퍼스
│  ├─ emb/
│  │  └─ doc2vec.model                 # (생성) Doc2Vec 모델
│  ├─ models/
│  │  ├─ regressor_cf.pkl              # (생성) Ridge(NumPy GD) 파라미터(타깃별)
│  │  └─ midi2score_transformer.pt     # (생성) Transformer 백엔드 파라미터
│  └─ exports/
│     ├─ predictions_chunks.csv        # (생성) Doc2Vec/Ridge 청크 예측(0–1)
│     ├─ predictions_tracks.csv        # (생성) Doc2Vec/Ridge 트랙 평균(0–1)
│     ├─ predictions_chunks_0to100.csv # (생성) Doc2Vec/Ridge 0–100 환산본
│     ├─ predictions_tracks_0to100.csv # (생성) Doc2Vec/Ridge 0–100 환산본
│     ├─ predictions_chunks_transformer.csv            # (생성) Transformer 청크 예측(0–1)
│     ├─ predictions_tracks_transformer.csv            # (생성) Transformer 트랙 평균(0–1)
│     ├─ predictions_chunks_transformer_0to100.csv     # (생성) Transformer 0–100 환산본
│     └─ predictions_tracks_transformer_0to100.csv     # (생성) Transformer 0–100 환산본
└─ Midi2Vec/                           # (옵션) 원본 Git 프로젝트 클론 폴더
   └─ ...
```

> **중복/뻥튀기 방지:** 재귀 스캔에서 `data/`, `work/`, `Midi2Vec/` 는 제외합니다.
> 실제 학습·예측은 **`data/midi_raw/`** 파일만 사용하고, 원본은 **`input_data/`**에 보관합니다.

---

## 설치 (Windows/Conda 기준)

```bash
conda create -n midi2score python=3.10 -y
conda activate midi2score

# 필수 패키지
pip install numpy pandas pyarrow gensim pretty_midi mido tqdm joblib matplotlib

# Doc2Vec + Transformer 학습용
# (PyTorch는 OS/환경에 따라 설치 방법이 다를 수 있으므로 공식 문서 권장)
pip install torch

# (선택) Jupyter
pip install jupyterlab ipywidgets
```

---

## 커널 크래시 방지 (노트북 맨 위 셀에 필수)

```python
import os
# 내부 BLAS/NumExpr 스레드 제한 — Windows에서 커널 크래시 방지
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMEXPR_NUM_THREADS"] = "1"
# sklearn/joblib 백엔드 혼선 제거
os.environ.pop("JOBLIB_START_METHOD", None)
print("thread caps set. JOBLIB_START_METHOD cleared.")
```

---

## 공통 파이프라인: 전처리 & 라벨링

두 백엔드는 **동일한 전처리/라벨** 위에서 동작합니다.

1. **환경 제한(안전 모드) + (옵션) 초기화**

   * 필요 시 `RESET_BUILD=True` 로 `data/midi_raw`, `work` 초기화

2. **입력 스캔 & 예외 안전 로딩**

   * 재귀 스캔 기준: `input_data/`
   * `safe_pretty_midi()`로 파싱 실패 시 `work/sanitized_midi/`에 mido 복구본 저장 후 재시도

3. **토큰화/스코어 함수 정의**

   * 토큰: `p{pitch} d{dur_bin} v{vel_bin}`
     (피치 / 양자화된 길이 / 양자화된 velocity)
   * 스코어:

     * `note_score`: 피치 동일 + 온셋 오차(±50ms) 매칭 기반 F1 유사 지표
     * `dynamic_score`: 매칭된 음들의 velocity Pearson 상관을 `[0,1]`로 리스케일
     * `pedal_score`: CC64 페달 구간 IoU

4. **타깃/후보 탐지(파일명 키워드)**

   * 타깃: `*note*target*`, `*pedal*target*`
   * 후보: `*bad*`, `*perfect*` 등(타깃 미포함)
   * `dynamic` 타깃이 따로 없으면 **`note` 타깃을 재사용** (간소화 규칙)

5. **라벨 생성 → `data/labels.csv`**

   * 타깃 vs 후보를 10초 청크 기준으로 비교 → `note/dynamic/pedal` 스코어 기록
   * 기존 라벨과 `track_id + chunk_id` 키로 병합(최근값으로 덮어쓰기)
   * `articulation_score`, `accent_score` 결측은 0.5로 채움

6. **코퍼스 구축 → `work/corpus.parquet`**

   * 후보 파일만 `data/midi_raw/`로 복사 후, `midi_to_chunks_tokens_safe()`로 청크 토큰화

이 단계까지 끝나면, 아래 두 백엔드 중 원하는 것을 골라 학습/예측을 돌릴 수 있습니다.

---

## 백엔드 1 — Doc2Vec + Ridge(NumPy GD)

1. **Doc2Vec 학습 → `work/emb/doc2vec.model`**

   * `TaggedDocument(words=tokens, tags=[track_id__chunk_id])`
   * (작은 데이터셋 기준 추천값) `vector_size=256, window=7, epochs=40, dm=1`

2. **임베딩 추출 & 라벨 조인**

   * `work/X_embeddings.parquet` : 태그별 Doc2Vec 벡터
   * `work/XY.parquet` : 벡터 + 라벨(`note_score`, `dynamic_score`, `pedal_score`)

3. **안정형 Ridge 학습(NumPy GD) → `work/models/regressor_cf.pkl`**

   * 타깃별(`note`, `dynamic`, `pedal`) 개별 모델 학습
   * 입력은 표준화하고, Ridge 손실을 Gradient Descent로 최소화 (단일 스레드)
   * 학습 시 **유효 라벨이 있는 샘플만 자동 사용**

4. **예측/내보내기**

   * `work/exports/predictions_chunks.csv` : 청크 단위 예측(0–1)
   * `work/exports/predictions_tracks.csv` : 트랙 평균 예측(0–1)
   * (표현용) `_0to100.csv` 두 종 저장

5. **평가(옵션)**

   * `labels.csv` ↔ `predictions_chunks.csv` 를 `track_id + chunk_id` 로 조인
   * NaN 필터링 후 **유효 샘플 기준 MAE** 계산
   * `work/exports/eval_chunk_mae.csv`, `work/exports/eval_track_mae.csv`에 저장

---

## 백엔드 2 — MIDI2ScoreTransformer (Transformer Encoder 회귀)

이 부분은 별도의 스크립트/노트북 셀에서 동작하며,
공통 전처리에서 생성한 `work/corpus.parquet`와 `data/labels.csv`를 그대로 사용합니다.

1. **코퍼스 + 라벨 로드**

   * `work/corpus.parquet`에서 `(track_id, chunk_id, tokens)` 로드
   * `data/labels.csv`에서 동일 키의 `(note_score, dynamic_score, pedal_score)` 조인
   * 세 타깃 중 최소 하나라도 존재하는 청크만 사용 (`dropna(how="all")`)

2. **시퀀스 토큰 vocab 구성**

   * 코퍼스 전체에서 토큰을 센 뒤,
     `["<pad>", "<unk>"] + sorted(고유 토큰)` 형태로 vocab 생성
   * 최대 시퀀스 길이는 관측 길이와 512 중 더 작은 값 사용

3. **Dataset/DataLoader**

   * 각 청크를 `[pad]`로 패딩/잘라 `MAX_LEN` 길이의 int64 시퀀스로 변환
   * 타깃 벡터는 `[note_score, dynamic_score, pedal_score]` (없는 타깃은 NaN에서 제외됨)

4. **Transformer 모델 (경량 Encoder)**

   * 임베딩 차원 128, `nhead=4`, `num_layers=2` 구성
   * 입력: 토큰 임베딩 + 위치 임베딩
   * Encoder 출력에서 **패딩을 제외한 평균 풀링** → `[B, d_model]`
   * 출력 헤드: `LayerNorm → Linear → ReLU → Linear(3) → Sigmoid`
     → `[note, dynamic, pedal]` ∈ `[0,1]^3`

5. **학습**

   * 손실: MSELoss
   * 옵티마이저: AdamW(lr=5e-4, weight_decay=1e-2)
   * 에폭: 40, 간단한 early-stopping(검증 손실 최소 시점 파라미터 유지)
   * Gradient clipping(`max_norm=1.0`)으로 폭발 방지
   * 학습 시 라벨·입력에 NaN이 섞이면 바로 에러를 내도록 방어

6. **모델 저장**

   * `work/models/midi2score_transformer.pt`에 아래 내용 저장:

     * `state_dict`
     * `vocab_tokens`, `token2id`, `id2token`
     * `pad_id`, `unk_id`, `max_len`
     * Transformer 설정(`d_model`, `nhead`, `num_layers`, `dim_feedforward`, `dropout`)

7. **단일 MIDI 예측 함수**

   * `midi_to_chunks_tokens_safe()`로 10초 청크 + 토큰 생성
   * 각 청크를 위 vocab 기반으로 인코딩 → 모델 forward
   * 반환:

     ```python
     {
       "chunk_predictions": [
         {
           "chunk_id": int, "t_start": float, "t_end": float,
           "note": float, "dynamic": float, "pedal": float,
         },
         ...
       ],
       "track_average": { "note": float, "dynamic": float, "pedal": float }
     }
     ```

8. **배치 예측 & CSV 저장**

   * 대상: `data/midi_raw/*.mid`, `*.midi`
   * 청크 예측 → `work/exports/predictions_chunks_transformer.csv`
   * 트랙 평균 → `work/exports/predictions_tracks_transformer.csv`
   * (표현용) 0–100 환산본 두 종도 같이 저장

---

## 입·출력 형식 (공통)

### 라벨 — `data/labels.csv`

| 컬럼                                           | 설명              |
| -------------------------------------------- | --------------- |
| `track_id`, `chunk_id`                       | 트랙/청크 식별자       |
| `t_start`, `t_end`                           | 청크 시간 범위(초)     |
| `note_score`, `dynamic_score`, `pedal_score` | [0,1] 스코어       |
| `articulation_score`, `accent_score`         | 현재 결측 시 0.5로 채움 |

> 타깃 부재 구간 등은 NaN이 존재할 수 있습니다. 학습은 타깃별 **유효 샘플만 자동 사용**합니다.

### 예측(청크) — Doc2Vec/Ridge

`work/exports/predictions_chunks.csv`

| 컬럼                                         | 설명        |
| ------------------------------------------ | --------- |
| `track_id`, `chunk_id`, `t_start`, `t_end` | 식별자/시간    |
| `note`, `dynamic`, `pedal`                 | 예측 [0,1]  |
| `articulation`, `accent`                   | 현재 상수 0.5 |

### 예측(트랙 평균) — Doc2Vec/Ridge

`work/exports/predictions_tracks.csv`

| 컬럼                         | 설명          |
| -------------------------- | ----------- |
| `track_id`                 | 트랙 식별자      |
| `note`, `dynamic`, `pedal` | 트랙 평균 [0,1] |
| `articulation`, `accent`   | 상수 0.5      |

### 예측(청크/트랙) — MIDI2ScoreTransformer

* `work/exports/predictions_chunks_transformer.csv`
* `work/exports/predictions_tracks_transformer.csv`

스키마는 위 Doc2Vec/Ridge 결과와 동일하며,
**백엔드만 다를 뿐 필드 이름과 의미는 같습니다.**

### (표현용) 0–100 스케일 — `_0to100.csv`

각 예측 파일을 `(값 × 100)`으로 변환하여 0–100 범위로 표현한 버전입니다.
**모델 학습/평가에는 원본 0–1 값을 사용하는 것을 권장합니다.**

```python
# 필요 시 수동 변환 예시
import pandas as pd

df = pd.read_csv("work/exports/predictions_chunks_transformer.csv")
for c in ["note","dynamic","pedal","articulation","accent"]:
    if c in df.columns:
        df[c] = (df[c] * 100).clip(0, 100)
df.to_csv("work/exports/predictions_chunks_transformer_0to100.csv", index=False)
```

---

## 현재 예제 데이터에서의 수치

아래 수치는 **현재 포함된 Bach 예제 파일들** 기준으로,
라벨(`labels.csv`)과 예측(`predictions_*.csv`)을 이용해 계산한 MAE입니다.

### Doc2Vec + Ridge (NumPy GD)

* **청크 MAE**

  * note:   약 **0.0211**
  * dynamic: 약 **0.2214**
  * pedal:   약 **0.1488**

* **트랙 평균 MAE**

  * note:   약 **0.0009**
  * dynamic: 약 **0.0039**
  * pedal:   약 **0.1088**

(작은 예제셋이므로, dynamic/pedal의 수치는 샘플 구성에 크게 영향을 받습니다.)

### MIDI2ScoreTransformer

* **청크 MAE** (동일 데이터 기준)

  * note:   약 **0.0444**
  * dynamic: 약 **0.3344**
  * pedal:   약 **0.1736**

현재 Transformer 쪽 평가는 청크 단위 기준으로만 확인했으며,
트랙 평균 평가는 필요 시 동일 방식으로 쉽게 추가할 수 있습니다.

---

## 신뢰도/확장 관련 메모

* **NaN 라벨 줄이기**

  * 각 타깃(note/dynamic/pedal)별로 **명확한 target MIDI**를 늘리고,
    비교할 **candidate**(good/bad 등)도 충분히 확보해야 합니다.
* **토큰화 개선**

  * 박자/템포 정규화, 길이·리듬 양자화, 페달 CC 전처리(노이즈 제거, 히스테리시스) 등을 더 정교하게 만들 여지가 있습니다.
* **백엔드 비교**

  * Doc2Vec + Ridge는 구조가 단순하고 해석이 쉬우며,
    MIDI2ScoreTransformer는 토큰 시퀀스를 직접 보는 대신 파라미터 수가 많아 과적합에 민감합니다.
* **articulation/accent**

  * 두 백엔드 모두 현재는 상수 0.5만 사용하지만,
    추후 라벨을 정의하면 동일한 구조로 확장할 수 있도록 필드를 미리 열어둔 상태입니다.

---

## 트러블슈팅

* **Jupyter 커널이 자주 죽음(Windows)**
  상단 스레드 제한 환경변수 설정이 필수입니다.
  `sklearn` 병렬 그리드서치 대신 **NumPy 기반 단일‑스레드 학습**과
  PyTorch 스레드 제한(`torch.set_num_threads(1)`)을 함께 사용하는 구성이 기본입니다.

* **라벨 NaN이 많음**
  해당 타깃의 target/candidate 쌍이 부족한 상황입니다.
  더 많은 연주 예제와 명확한 레이블을 추가해야 합니다.

* **파일이 중복 스캔됨**
  `input_data/`는 원본 보관용, 학습은 `data/midi_raw/`만 사용하는 구조입니다.
  재귀 스캔 시 `data/`, `work/`, `Midi2Vec/`는 항상 제외해야 합니다.

---

## 재현 요약

1. Conda 환경 생성 + 필수 패키지 설치
2. 노트북 맨 위에 스레드 제한 셀 실행
3. `input_data/`에 원본 MIDI 배치
4. 공통 전처리(타깃/후보 자동 탐지 → 라벨 생성 → 코퍼스 구축)
5. 원하는 백엔드 선택

   * Doc2Vec + Ridge(NumPy GD)
   * MIDI2ScoreTransformer(Transformer Encoder 회귀)
6. `work/exports/*.csv`에서 청크·트랙 단위 예측 및 (선택) 평가 결과 확인

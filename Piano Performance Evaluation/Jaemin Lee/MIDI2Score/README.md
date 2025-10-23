# MIDI2Score — Safe Doc2Vec + Ridge (NumPy) Pipeline

MIDI를 10초 청크로 분할한 뒤 **Doc2Vec 임베딩 → (안정형) Ridge 회귀(NumPy GD)** 로
청크 단위 **note / dynamic / pedal** 점수와 트랙 평균을 산출하는 실험 파이프라인입니다.
(현재 `articulation`, `accent`는 상수 0.5로 출력)

> ⚠️ 연구/프로토타입용. MIDI 파싱·스코어링은 간소화된 규칙 기반이며, 타깃 데이터가 적거나 불균형하면 신뢰도가 낮을 수 있습니다.

---

## 폴더 구조

```
MIDI2Score/
├─ Midi2Vec.ipynb                      # 전체 파이프라인 노트북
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
│  │  └─ regressor_cf.pkl              # (생성) 안정형 Ridge(NumPy GD) 파라미터(타깃별)
│  └─ exports/
│     ├─ predictions_chunks.csv        # (생성) 청크 단위 예측(0–1)
│     ├─ predictions_tracks.csv        # (생성) 트랙 평균 예측(0–1)
│     ├─ predictions_chunks_0to100.csv # (생성) 0–100 환산본
│     └─ predictions_tracks_0to100.csv # (생성) 0–100 환산본
└─ Midi2Vec/                           # (옵션) 원본 Git 프로젝트 클론 폴더
   └─ ...
```

> **중복/뻥튀기 방지:** 재귀 스캔에서 `data/`, `work/`, `Midi2Vec/` 는 제외합니다.
> 실제 학습·예측은 **`data/midi_raw/`** 파일만 사용합니다(원본은 **`input_data/`** 보관).

---

## 설치 (Windows/Conda 권장)

```bash
conda create -n midi2score python=3.10 -y
conda activate midi2score

# 필수 패키지
pip install numpy pandas pyarrow gensim pretty_midi mido tqdm joblib matplotlib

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

## 실행 순서(체크리스트)

1. **환경 제한(안전 모드) + (옵션) 초기화**
   필요 시 `RESET_BUILD=True` 로 `data/midi_raw`, `work` 초기화
2. **입력 스캔 & 예외 안전 로딩**

   * 재귀 스캔 기준: `input_data/`
   * `safe_pretty_midi()`로 파싱 실패 시 `work/sanitized_midi/`에 mido 복구본 저장 후 재시도
3. **토큰화/스코어 함수 정의**

   * 토큰: `p{pitch} d{dur_bin} v{vel_bin}`
   * 스코어:

     * `note_score`: 피치 동일 + 온셋 오차(±50ms) 매칭 기반 F1 유사
     * `dynamic_score`: 매칭된 음들의 velocity Pearson → `[0,1]` 리스케일
     * `pedal_score`: CC64 페달 구간 IoU
4. **타깃/후보 탐지(파일명 키워드)**

   * 타깃: `*note*target*`, `*pedal*target*`
   * 후보: `*bad*`, `*perfect*` 등(타깃 미포함)
   * `dynamic` 타깃 부재 시 **`note` 타깃으로 대체**(간소화 규칙)
5. **라벨 생성 → `data/labels.csv`**

   * 타깃 vs 후보를 10초 청크 기준 비교 → `note/dynamic/pedal` 스코어 기록
   * 기존 라벨과 `track_id + chunk_id` 키로 병합(최근값으로 덮어쓰기)
   * `articulation/accent` 결측은 0.5로 채움
6. **코퍼스 구축 → `work/corpus.parquet`**

   * candidate만 `data/midi_raw/`로 복사 후 청크 토큰화
7. **Doc2Vec 학습 → `work/emb/doc2vec.model`**

   * `TaggedDocument(words=tokens, tags=[track_id__chunk_id])`
   * (소데이터셋 권장) `vector_size=256, window=7, epochs=40, dm=1`
8. **임베딩 추출 & 라벨 조인**

   * `work/X_embeddings.parquet` (임베딩)
   * `work/XY.parquet` (임베딩+라벨 조인)
9. **안정형 Ridge 학습(NumPy GD) → `work/models/regressor_cf.pkl`**

   * 타깃별(`note`, `dynamic`, `pedal`) 개별 모델
   * 표준화 후 Gradient Descent로 Ridge 최소화 (단일 스레드)
10. **예측/내보내기**

    * `work/exports/predictions_chunks.csv` (청크)
    * `work/exports/predictions_tracks.csv` (트랙 평균)
    * (표현용) `_0to100.csv` 두 종 저장
11. **평가(옵션)**

    * `labels.csv` ↔ `predictions_chunks.csv` 를 `track_id + chunk_id` 로 조인
    * NaN 필터링 후 **유효 샘플 기준 MAE** 출력/저장
    * `work/exports/eval_chunk_mae.csv`, `work/exports/eval_track_mae.csv`

---

## 입·출력 형식

### 라벨 — `data/labels.csv`

| 컬럼                                           | 설명              |
| -------------------------------------------- | --------------- |
| `track_id`, `chunk_id`                       | 트랙/청크 식별자       |
| `t_start`, `t_end`                           | 청크 시간 범위(초)     |
| `note_score`, `dynamic_score`, `pedal_score` | [0,1] 스코어       |
| `articulation_score`, `accent_score`         | 현재 결측 시 0.5로 채움 |

> 타깃 부재 구간 등은 NaN이 존재할 수 있습니다. 학습은 타깃별 **유효 샘플만 자동 사용**합니다.

### 예측(청크) — `work/exports/predictions_chunks.csv`

| 컬럼                                         | 설명        |
| ------------------------------------------ | --------- |
| `track_id`, `chunk_id`, `t_start`, `t_end` | 식별자/시간    |
| `note`, `dynamic`, `pedal`                 | 예측 [0,1]  |
| `articulation`, `accent`                   | 현재 상수 0.5 |

### 예측(트랙 평균) — `work/exports/predictions_tracks.csv`

| 컬럼                         | 설명          |
| -------------------------- | ----------- |
| `track_id`                 | 트랙 식별자      |
| `note`, `dynamic`, `pedal` | 트랙 평균 [0,1] |
| `articulation`, `accent`   | 상수 0.5      |

### (표현용) 역정규화 0–100 — `_0to100.csv`

보고/시각화를 위해 (값 × 100) 변환(클립 0–100).
**모델 학습/평가에는 원본 0–1 사용 권장.**

```python
# 필요 시 수동 변환 예시
import pandas as pd

df = pd.read_csv("work/exports/predictions_chunks.csv")
for c in ["note","dynamic","pedal","articulation","accent"]:
    if c in df.columns:
        df[c] = (df[c] * 100).clip(0, 100)
df.to_csv("work/exports/predictions_chunks_0to100.csv", index=False)
```

---

## 신뢰도 개선 팁

* **NaN 라벨 줄이기**
  각 타깃(note/dynamic/pedal)별로 **명확한 target MIDI**를 늘리고, 비교할 **candidate**(good/bad 등)도 충분히 확보하세요.

* **토큰화 개선**
  박자/템포 정규화, 길이·리듬 양자화, 페달 CC 전처리(노이즈 제거, 히스테리시스) 등을 정교화합니다.

* **임베딩/모델 강화**
  Doc2Vec 하이퍼파라미터(`vector_size`, `window`, `dm`) 튜닝.
  대안 임베딩(TF‑IDF, Word2Vec 평균, Transformer 기반)과 간단한 MLP/트리 모델 실험(단, 스레드 수 제한 유지).

---

## 트러블슈팅

* **Jupyter 커널이 자주 죽음(Windows)**
  상단 스레드 제한 환경변수 설정(필수).
  `sklearn` 병렬 그리드서치 대신 **NumPy 기반 단일‑스레드 학습** 사용(본 리포 기본).

* **라벨 NaN이 많음**
  해당 타깃의 target/candidate 쌍 부족. 타깃별 target MIDI를 추가해 커버리지 확보.

* **파일이 중복 스캔됨**
  `input_data/`는 보관용, 학습은 `data/midi_raw/`만 사용.
  노트북은 `data/`, `work/`, `Midi2Vec/`를 스캔에서 제외하도록 구현되어 있음.

---

## 재현(요약)

1. 커널 스레드 제한 셀 실행
2. `input_data/`에 원본 배치
3. 타깃/후보 자동 탐지 → 라벨 생성
4. 코퍼스 구축 & Doc2Vec 학습
5. 안정형 Ridge(NumPy GD) 학습
6. 예측/내보내기(0–1) 및 (표현용) 0–100 저장
7. (옵션) MAE 평가 결과 저장

---

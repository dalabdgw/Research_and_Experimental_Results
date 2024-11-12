calculate_note_accuracy(input_df, target_df):
    Initialize chunk_scores as empty list         # 청크별 점수를 저장할 리스트 초기화
    Initialize overall_chunks as 0                # 총 청크 개수를 카운트하기 위한 변수 초기화

    # Step 1: 데이터 전처리 - 노트 데이터를 리스트로 변환
    input_notes = [eval(note) for note in input_df['note']]   # 문자열로 저장된 노트 데이터를 리스트 형태로 변환
    target_notes = [eval(note) for note in target_df['note']] # 정답 노트 데이터도 동일하게 변환
    
    # Step 2: 10개씩 청크 단위로 분할
    input_chunks = Split input_notes into chunks of 10        # 연주 데이터를 10개 노트 단위로 청크 생성
    target_chunks = Split target_notes into chunks of 10      # 정답 데이터를 10개 노트 단위로 청크 생성

    # Step 3: 각 청크 비교
    For each (input_chunk, target_chunk) in (input_chunks, target_chunks):
        Initialize chunk_penalties as 0                       # 각 청크별 패널티 점수 초기화

        # 청크 안의 노트 데이터에서 중복 제거
        input_flat_chunk = Flatten input_chunk, remove 0s, and remove duplicates    # input_chunk를 평탄화하고 중복 및 0 제거
        target_flat_chunk = Flatten target_chunk, remove 0s, and remove duplicates  # target_chunk도 동일하게 처리

        # 빈 청크 건너뛰기
        If input_flat_chunk or target_flat_chunk are empty:    # 둘 중 하나라도 비어있으면 건너뜀
            Continue to next chunk

        # Step 4: 청크 점수 계산
        input_combined = Convert input_flat_chunk to set       # input_flat_chunk를 집합으로 변환하여 중복 제거
        target_combined = Convert target_flat_chunk to set     # target_flat_chunk도 집합으로 변환

        # 비일치하는 노트의 개수 계산
        mismatch_count = Count items in input_combined not in target_combined + Count items in target_combined not in input_combined
                                                              # 두 집합 간 비일치하는 노트 수를 계산
        penalty_score = mismatch_count * 5                     # 비일치 개수에 따라 패널티 점수 계산
        chunk_score = Max(100 - penalty_score, 0)             # 100점에서 패널티를 뺀 청크 점수 계산

        Append chunk_score to chunk_scores                    # 청크 점수를 리스트에 추가
        Increment overall_chunks by 1                         # 청크 개수 증가

    # Step 5: 최종 정확도 계산
    If overall_chunks == 0:                                  # 만약 청크가 하나도 없으면 0.00% 반환
        Return "0.00%"

    # 청크 점수 평균 계산
    note_accuracy = Average of chunk_scores                  # 모든 청크 점수의 평균을 최종 정확도로 계산
    Return note_accuracy formatted as percentage string      # 퍼센트 형태의 문자열로 반환

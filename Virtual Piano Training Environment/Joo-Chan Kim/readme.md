## 📒Research Notes

### -04.16- 

<ol type="I">
  <li> Oculus Unity Sample Project 분석 https://github.com/oculus-samples </li><br>
  <li> Unity 공식 문서 AR기능 자료 검색 https://docs.unity3d.com/kr/2022.3/Manual/AROverview.html </li><br>
  <li> Oculus 공식 Unity SDK 자료 검색 https://developer.oculus.com/downloads/unity/ </li><br>
  <li> 비슷한 프로젝트 조사 밑 분석 <br>
      https://youtu.be/SgMQGTcPYMI?si=iq_DfL5V_cxl53h-
    <br>
      https://youtu.be/SgMQGTcPYMI?si=Qbrv-iKHq-37-q_B
    <br>
      https://youtu.be/mhlUAW-4sFE?si=BYkK_oEro0_nAQyp
    <br>
    https://www.reddit.com/r/Unity3D/comments/6cob2h/pianoboard_augmented_reality_piano_app_for/?rdt=42798
    <br>
  </li>
  <li>Unity와 CNN 을 결합하는 방법)  <br> https://ctkim.tistory.com/entry/Unity-%EC%9C%A0%EB%8B%88%ED%8B%B0%EC%97%90%EC%84%9C-AI%EB%AA%A8%EB%8D%B8%ED%99%9C%EC%9A%A9-Onnx-Barracuda</li>
  <li>Vuforia와 Unity 를 이용한 논문 분석 <br> 
    <p><b>Vuforia는 교차 플랫폼 증강 현실(AR) 및 혼합 현실(MR) 애플리케이션 개발 플랫폼으로, 다양한 하드웨어(모바일 기기와 Microsoft HoloLens 같은 혼합 현실 헤드 마운트 디스플레이(HMD) 등)에서 뛰어난 추적 기능과 성능을 제공함.</b><br>https://developer.vuforia.com/library/getting-started/getting-started-vuforia-engine-unity</p> 
    <h4> Vuforia & Unity 논문 ▼ </h4>
    https://www.dbpia.co.kr/journal/articleDetail?nodeId=NODE10475199
    <h5>Summary</h5>
    <p>이 논문은 증강 현실 (AR) 기술을 영어 회화 교육에 적용하는 방법을 연구한 것입니다. 연구 결과, Unity3D 증강 현실 엔진과 Vuforia SDK를 통합하여 AR 기술을 영어 회화 교육에 적용하고, 합성곱 신경망 (CNN)을 개선하고, 연결주의적 시계열 분류 (CTC-CNN) 기반의 영어 음성 인식 시스템을 제안했습니다. 실험 결과, 제안된 모델은 높은 성능을 보여주며, 소음이 있는 영어 음성 인식에서도 높은 정확도를 보였습니다. 이 연구는 영어 회화 교육에 효과적으로 적용될 수 있으며, 영어 회화 교육의 혁신과 효율성 향상을 위한 새로운 참고 방법을 제공할 수 있습니다.</p>
  </li>
</ol>

<hr>
<h3>-04.17-</h3>
<ol type="I">
<li>Unity 가상환경 셋팅</li><br>
<li>리듬게임 Project 판정 분석하기<br>
2D 리듬게임의 판정 방법은 다음과 같다. <br>
  <ul>
    <li>구분석 작업 (Miss,Bad,Good,Perfect) 총 4개로 작업 하였음. </li><br>
    <li>구분선에 Ontrigger과 Rigid 컴포넌트로 노트를 감지.</li><br>
    <li>구분선 기준으로 버튼을 눌렀을 때 조건문으로 계산함.</li><br>
    <li><b>가상 현실에서의 판정 방법은 더 조사 해야 할 것 같다.</b></li>
    
    
        public enum judges { NONE = 0, BAD, GOOD, PERFECT, MISS };
    void Start()
    {
        if (noteType == 1) keyCode = KeyCode.D;
        else if (noteType == 2) keyCode = KeyCode.F;
        else if (noteType == 3) keyCode = KeyCode.J;
        else if (noteType == 4) keyCode = KeyCode.K;
    }
    public void Initialize()
    {
        judge = GameManager.judges.NONE;
    }
    void Update()
    {
        transform.Translate(Vector3.down * GameManager.instance.noteSpeed);
        // 사용자가 노트 키를 입력한 경우
        if(Input.GetKey(keyCode))
        {
            // 해당 노트에 대한 판정을 진행합니다.
            GameManager.instance.processJudge(judge, noteType);
            // 노트가 판정 선에 닿기 시작한 이후로는 해당 노트를 제거합니다.
            if (judge != GameManager.judges.NONE) gameObject.SetActive(false);
        }
    }
    public void Judge()
    {
        // 해당 노트에 대한 판정을 진행합니다.
        GameManager.instance.processJudge(judge, noteType);
        // 노트가 판정 선에 닿기 시작한 이후로는 해당 노트를 제거합니다.
        if (judge != GameManager.judges.NONE) gameObject.SetActive(false);
    }
    private void OnTriggerEnter2D(Collider2D other)
    {
        if(other.gameObject.tag == "Bad Line")
        {
            judge = GameManager.judges.BAD;
        }
        else if(other.gameObject.tag == "Good Line")
        {
            judge = GameManager.judges.GOOD;
        }
        else if (other.gameObject.tag == "Perfect Line")
        {
            judge = GameManager.judges.PERFECT;
            if(GameManager.instance.autoPerfect)
            {
                GameManager.instance.processJudge(judge, noteType);
                gameObject.SetActive(false);
            }
        }
        else if (other.gameObject.tag == "Miss Line")
        {
            judge = GameManager.judges.MISS;
            GameManager.instance.processJudge(judge, noteType);
            gameObject.SetActive(false);
        }
    }

  </ul>
</li> <!--중간 시험 끝나는 주 부터 프로젝트 개발하면서 실습 할 예정이기에 개발 하기 전 구조 설계.-->
  <li>노트 오브젝트의 대한 디자인 패턴 적용 방법 참고하기(오브젝트 풀링)</li><br>
  <li>Meta Quest 와 Unity의 작동 구조를 분석(실습)하여야 판정 알고리즘을 작성하기 편할듯 함.</li><br>
  <li>노트 프리펩을 가상현실에서 피아노 기준으로 생성하기 위해 AR Tracked Object Manager 컴포넌트 기능 공부<br>https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@3.0/manual/tracked-object-manager.html  
  </li><br>
  <li>Unity AR Foundation 기능 메뉴얼 <br>
  https://docs.unity3d.com/Packages/com.unity.xr.arfoundation@6.0/manual/index.html <br>
    https://velog.io/@likefeb16220/Unity-ARFoundation-Sample
  </li>
</ol>

<hr>
<h3>-05.13-</h3>
<ol type="I">
<li><b> Unity Develop </b> <br>(피아노 input value 확인 하려면 Asset이 필요함. <br> 현재 Asset 준비가 안되어있어, 개발중인 Ai를 Unity에 삽입 가능한지 연구)</li>
<li><b>Insert the Ai model into Unity</b> <br> 
AI 모델을 훈련시키고, 그 모델을 Unity에서 사용할 수 있는 형식으로 변환. TensorFlow Lite나 ONNX와 같은 프레임워크는 모델을 
  Unity에서 사용할 수 있는 형식으로 변환해야함.
</li>
<li><b>자료 모음</b> <br>
https://docs.unity3d.com/Packages/com.unity.barracuda@1.0/manual/Exporting.html  <br>
https://github.com/asus4/tf-lite-unity-sample <br>
https://github.com/asus4/onnxruntime-unity
</li>

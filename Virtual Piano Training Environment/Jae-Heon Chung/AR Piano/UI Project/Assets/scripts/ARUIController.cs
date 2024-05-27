using System.Collections;
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;

public class ARUIController : MonoBehaviour
{
    public GameObject sheetMusicPanel; // 악보 패널
    public Button toggleButton; // 토글 버튼

    void Start()
    {
        toggleButton.onClick.AddListener(ToggleSheetMusic);
        sheetMusicPanel.SetActive(false); // 초기 상태는 비활성화
    }

    void ToggleSheetMusic()
    {
        bool isActive = sheetMusicPanel.activeSelf;
        sheetMusicPanel.SetActive(!isActive); // 패널 활성화/비활성화 토글
    }
}


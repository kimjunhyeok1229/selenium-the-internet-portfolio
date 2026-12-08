# the-internet Selenium Practice

[the-internet.herokuapp.com](https://the-internet.herokuapp.com)을 대상으로 Selenium(Python) + pytest 자동화 테스트를 직접 작성한 연습 프로젝트입니다.

## 기술 스택

- Python 3, Selenium 4, pytest, pytest-html
- GitHub Actions (headless Chrome)

## 실행 방법

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

pytest -ra                      # 전체 실행, skip/xfail 사유 표시
pytest test_login.py -ra        # 파일 단위 실행
pytest "파일.py::함수이름"        # 특정 테스트만
pytest --html=report.html --self-contained-html
```

헤드리스 실행: `HEADLESS=1 pytest` (PowerShell: `$env:HEADLESS="1"; pytest`)

## 테스트 범위

| 페이지 | TC 접두사 | 핵심 기법 |
|---|---|---|
| Form Authentication | TC-LOGIN | parametrize, 성공/실패 케이스, 에러 메시지 검증 |
| Checkboxes | TC-CHECKBOX | `is_selected`, 상태 토글 |
| Add/Remove Elements | TC-ADD | 개수 검증, 커스텀 대기(lambda) |
| Dropdown | TC-DD | `Select`, `pytest.raises`, parametrize |
| JavaScript Alerts | TC-ALERT | `alert_is_present`, 확인/취소/입력 |
| Frames / iFrame | TC-FRAME | `switch_to.frame`, 중첩 프레임, TinyMCE 입력 |
| Multiple Windows | TC-WIN | 창 핸들 전환 |
| Hovers | TC-HOVER | `ActionChains.move_to_element` |
| Key Presses | TC-KEY | `Keys`, 포커스 확인 |
| Dynamic Loading | TC-DL | 명시적 대기, `staleness_of`, `invisibility_of_element_located` |
| Dynamic Controls | TC-DC | 비동기 상태 변화 대기, 사이트 버그를 `xfail(strict=True)`로 기록 |
| Disappearing Elements | TC-DE | 랜덤 UI 대응(항상 있는 항목/가끔 있는 항목 분리), 반복 실행 |
| Shifting Content | TC-SC | 위치가 아닌 텍스트로 요소 탐색, `location` 이동 거리 범위 검증 |

## CI

`.github/workflows/selenium-test.yml`: push/PR 시 headless Chrome으로 전체 테스트를 실행하고, HTML 리포트를 아티팩트로 업로드합니다.

## 참고

- 테스트 대상은 외부 연습용 사이트라 네트워크 상태에 따라 간헐적으로 느릴 수 있습니다.
- Disappearing/Shifting Content의 일부 케이스는 랜덤 변화가 나타나지 않으면 skip됩니다(`-ra`로 사유 확인).

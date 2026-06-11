# hwp-automation

한/글(HWP) 워드프로세서를 COM으로 자동화하는 **타입 안전** Python 라이브러리.

HWP 자동화의 고질적인 문제 — 문자열 액션 ID, 동적 디스패치, 매직 정수 — 를
`basedpyright` strict 모드를 통과하는 타입 표면 뒤로 봉인합니다. 모든 설계
결정은 실제 HWP 인스턴스 실측에 근거합니다 ([docs/design-analysis.md](docs/design-analysis.md)).

```python
from hwp_automation import Hwp, InsertText

with Hwp() as hwp:
    hwp.execute(InsertText(text="안녕하세요"))   # 실패 시 HwpActionError

    with hwp.insert_table(3, 2) as table:        # 종료 시 캐럿이 표 밖 보장
        table.write_rows([["이름", "점수"], ["홍길동", "98"], ["김철수", "85"]])
        assert table[1, 1].text == "98"

    hwp.save_as(r"C:\docs\out.hwp")
```

## 특징

- **액션 빌더 162개** — HWP의 "액션 + 파라미터셋" 관용구(`GetDefault → 필드
  설정 → Execute`)를 dataclass 하나로 봉인. 액션 ID는 한컴 공식 문서
  (ActionObject.pdf)와 런타임 프로브(`CreateAction` 오라클)로 전수 검증.
- **Table/Cell 도메인 객체** — 셀 주소(0-based)·행/열 삽입/삭제·일괄
  읽기/쓰기를 핸들 기반 API로. 셀 지우기·텍스트 스캔 등 모든 COM 시퀀스는
  실측으로 확정 (표준처럼 보이는 시퀀스가 실제로는 동작하지 않는 경우가 흔함).
- **예외 계층** — `com_error`(HRESULT)·액션 실패·표 전제 위반·스캔 실패가
  각각 `HwpComError`/`HwpActionError`/`HwpTableError`/`HwpScanError`로.
- **필드(누름틀) 조작** — `create_field`/`put_field_text`/`get_field_list` 등
  문서 템플릿 자동화의 핵심 API.
- **안전한 생명주기** — 싱글톤 + 컨텍스트 매니저. 종료 시 *우리가 띄운*
  Hwp.exe PID만 정리하므로 사용자가 따로 열어 둔 한/글 문서를 건드리지 않음.

## 요구사항

- Windows + 한컴오피스 한/글 (실측·테스트는 한/글 2024 기준)
- Python ≥ 3.12, [uv](https://docs.astral.sh/uv/)

## 시작하기

```powershell
git clone <repo-url>
cd hwp_automation_v2
uv sync
uv run pytest -m integration   # 실제 HWP 인스턴스로 전체 검증 (선택)
```

### 자주 쓰는 패턴

```python
from hwp_automation import Hwp, MoveId
from hwp_automation.actions import CellBorderFill, TableCreation

with Hwp() as hwp:
    # 파일 I/O — 포맷 빈 문자열이면 자동 인식
    hwp.open(r"C:\docs\template.hwp")

    # 누름틀 필드 채우기 (문서 템플릿 자동화)
    hwp.put_field_text("성명", "홍길동")
    print(hwp.get_field_list())

    # 캐럿 이동 + 단순 액션
    hwp.move_pos(MoveId.BOTTOM_OF_FILE)
    hwp.run("BreakPara")

    # 표 — 폭/높이 등 세부 옵션은 빌더로 전달
    t = hwp.insert_table(2, 2, creation=TableCreation(width_type=2))
    t.apply_at(0, 0, CellBorderFill())   # 미모델 영역은 액션 빌더 탈출구로
    t.exit()

    # 텍스트 추출 — UNICODE 고정 ("TEXT"는 cp949 손실)
    text = hwp.get_text()
```

## 아키텍처

```
사용자 코드 (basedpyright strict 통과)
  → hwp_automation/domain/        도메인 객체 (Table/Cell — cast/Any 0개)
  → hwp_automation/core/hwp.py    Hwp 파사드 (싱글톤, 생명주기, 예외 변환)
  → hwp_automation/_com.py        Protocol 타입 경계 + cast
  → generated.py / win32com       동적 COM 디스패치 (파사드 내부에 격리)
```

- `generated.py`(makepy 산출물)는 **참고 카탈로그 전용** — 타입 소스가 아님.
  정식 타입 경계는 손으로 키우는 `_com.py`의 Protocol.
- 설계 경위·실측 데이터·폐기된 대안은 [docs/design-analysis.md](docs/design-analysis.md)
  부록 A~G에 기록되어 있음. 아키텍처를 바꾸기 전에 반드시 읽을 것.

## 개발

```powershell
uv run basedpyright            # 타입 체크 (strict, 0 errors가 머지 기준)
uv run ruff check              # 린트
uv run ruff format             # 포맷
uv run pytest -m integration   # 통합 테스트 (실제 HWP 필요)
uv run python tools/_gen_init.py   # actions/__init__.py 재생성 (빌더 추가 후)
```

통합 테스트와 `tools/_probe_*.py` 프로브는 실제 HWP 프로세스를 띄웁니다 —
한/글로 다른 문서를 작업 중일 때는 실행하지 마세요 (프로세스 정리는 자체
PID만 대상으로 하지만, 모달 대화상자 억제 등이 간섭할 수 있습니다).

## 라이선스

[MIT](LICENSE). "한글", "한/글", "한컴오피스"는 한글과컴퓨터의 상표이며,
이 프로젝트는 한글과컴퓨터와 무관한 비공식 자동화 라이브러리입니다.
사용을 위해서는 정식 한컴오피스 라이선스가 필요합니다.

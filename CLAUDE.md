# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

한글(HWP) 워드프로세서를 COM으로 자동화하는 타입 안전 Python 라이브러리. Windows 전용이며 pywin32 기반. 설계 근거와 실측 데이터는 [docs/design-analysis.md](docs/design-analysis.md)에 있다 — 아키텍처 결정을 바꾸기 전에 반드시 읽을 것 (특히 부록 C·D·E의 런타임 실측 결과).

## 명령어

uv를 사용한다 (`uv sync`로 환경 구성).

```powershell
uv run basedpyright            # 타입 체크 (strict 모드, 0 errors 유지)
uv run ruff check              # 린트
uv run ruff format             # 포맷
uv run pytest                  # 테스트 (integration 마커는 기본 제외 아님 — 아래 참고)
uv run pytest -m integration   # 실제 HWP 인스턴스 필요한 통합 테스트
uv run pytest tests/test_insert_text.py::test_insert_text_roundtrip  # 단일 테스트
uv run python tools/_gen_init.py   # actions/__init__.py 재생성 (빌더 추가 후)
```

- 현재 테스트는 전부 `@pytest.mark.integration` — 실제 HWP 설치 + Windows 필요.
- pytest는 `-p no:faulthandler`가 설정되어 있다. HWP `Quit()`이 COM 연결을 즉시 끊어 RPC_S_CALL_FAILED SEH를 유발하기 때문 — 제거하지 말 것.

## 아키텍처

### 타입 전략 (가장 중요한 결정)

- **`hwp_automation/generated.py`** — makepy 산출물(263개 COM 클래스)을 벤더링한 것. **참고 카탈로그 전용**: 어떤 액션·파라미터셋·필드·dispid가 존재하는지 조회할 때만 쓴다. 타입 소스로 import하지 않으며(전부 Any), 손으로 수정하지 않는다. ruff/basedpyright에서 제외되어 있다.
- **`hwp_automation/_com.py`** — 정식 타입 경계. 파사드가 실제로 쓰는 COM 표면만 손으로 작성한 Protocol(structural typing). 새 COM 메서드가 필요하면 generated.py를 참고해 여기에 추가한다.
- generated.py 전체를 .pyi로 자동 생성하는 안은 **폐기됨** (부록 E). 이름 휴리스틱의 dispatch 그래프 복원 정답률이 31%에 불과해 거짓 타입 안전을 만들기 때문.

### 레이어

```
사용자 코드 (strict 통과)
  → hwp_automation/domain/        도메인 객체 (Table/Cell — cast/Any 0개)
  → hwp_automation/core/hwp.py   Hwp 파사드 (싱글톤, 생명주기, 예외 변환)
  → hwp_automation/_com.py        Protocol 타입 경계 + cast
  → generated.py / win32com       동적 COM 디스패치 (Any, 파사드 내부에 격리)
```

- **`Hwp.execute()`는 실패 시 `HwpActionError`를 던진다** (반환 None). bool이 정보인 흐름(프로브)은 `try_execute()`. COM 오류는 전부 `HwpComError`로 변환.
- **도메인 객체는 실측 위에서만 설계한다** (부록 G의 Table이 모범: PoC 프로브 → 게이트 → 구현). COM 시퀀스는 표준처럼 보여도 실측 전 신뢰 금지 — "셀 블록+Delete"가 실제로는 셀 내용을 못 지우는 식의 함정이 흔하다.
- InitScan/GetText/ReleaseScan 스캔 프리미티브는 `Hwp.get_selected_text()` 한 곳에 봉인 — 다른 곳에서 직접 쓰지 말 것 (상태 누수).

### 액션 빌더 패턴 (actions/)

HWP의 "액션 + 파라미터셋" 관용구(`GetDefault → 필드 설정 → Execute`)에서 액션 ID·셋 이름·필드명이라는 세 개의 stringly-typed 네임스페이스를 단일 dataclass로 봉인한다:

- 각 빌더는 `ParameterAction` 상속 dataclass: `action_id`/`set_name` ClassVar + `fill(pset)` 구현.
- **self-contained 패턴**: 각 그룹 모듈(text.py, table.py, misc*.py …)이 자기 셋 Protocol(`H*Set`, `HasHSet` 상속)을 자체 정의한다. 모듈 간 의존 없음.
- 빌더 필드는 `T | None = None` — None이면 GetDefault 기본값 유지.
- `Hwp.execute(builder)`가 GetDefault → fill → Execute를 캡슐화.
- **`actions/__init__.py`는 `tools/_gen_init.py`로 생성** — 빌더 추가/삭제 후 손으로 고치지 말고 재생성할 것.
- 새 빌더의 필드 타입은 generated.py의 해당 `H*` 클래스 `_prop_map_put_`을 근거로 한다 (`tools/_extract_specs.py` 참고).
- **`action_id`의 근거는 한컴 공식 문서** (`tools/_action_table.json` = ActionObject.pdf 추출본, 빌더별 판정은 `tools/_builder_decisions.json`, 경위는 design-analysis.md 부록 F). "TODO: 미검증" 주석이 남은 빌더 ~50개는 문서·런타임 모두 미확인 — `tools/_probe_action_pairing.py`(CreateAction 오라클)로 검증 전까지 신뢰하지 말 것. GetDefault 반환값은 컨텍스트 의존이라 **음성 증거로 못 쓴다**.

### HWP 런타임 제약 (실측, 부록 D)

- **텍스트 추출은 `GetTextFile("UNICODE", ...)` 고정** — "TEXT" 포맷은 cp949 인코딩 손실로 한글이 깨진다.
- **attach 불가**: `GetActiveObject`가 실패한다(ROT 미등록). 콜드 스타트 ~2.3초 → `Hwp`는 싱글톤으로 재사용.
- **`Quit()` 후 Hwp.exe가 잔존**할 수 있다. 정리는 반드시 우리가 띄운 PID(`_owned_pids`)만 taskkill — **무차별 `taskkill Hwp.exe` 금지** (사용자가 별도로 한글 작업 중일 수 있음).
- 바인딩은 `gencache.EnsureDispatch` (early-binding) — late-bound `Dispatch`는 쓰지 않는다.

## 컨벤션

- basedpyright strict **0 errors**가 머지 기준. unsafe COM 경계(`cast`)는 파사드·빌더 `fill` 내부에만 둔다.
- 주석·docstring은 한국어.
- 설계 변경 제안에는 측정·실증 근거를 첨부한다 (이 저장소의 기존 결정들이 전부 PoC 실측 기반).

# `generated.py` 구조 분석 및 타입 안전 래퍼 설계 보고서

> 대상: `hwp_automation/generated.py` (`python -m win32com.client.makepy "HWPFrame.HwpObject"` 산출물)
> 목표: 이 파일을 런타임 기반(transport)으로 삼아 **타입 안전성을 최우선**으로 하는 자동화 유틸리티 라이브러리 설계
> 작성일: 2026-06-10

---

## 0. 요약 (TL;DR)

- `generated.py`는 HWP COM 타입 라이브러리(TypeLib)를 makepy가 기계 번역한 **early-binding 캐시**다. 263개의 `DispatchBaseClass` 인터페이스 + 1개 coclass(`HwpObject`) + 2개 이벤트 싱크로 구성된다.
- 이 파일은 "생성된 코드"임에도 **정적 타입 안전성이 사실상 0이다.** 모든 메서드 반환은 `Any`, 모든 COM 객체 반환은 타입 소거된 `Dispatch`, 액션·파라미터셋·필드·enum이 전부 문자열/매직 정수로 표현된다. `pyproject.toml`이 `basedpyright` **strict 모드**를 켜 두었지만 `generated.py`에 대해서는 strict가 무의미한 상태다.
- 그러나 동시에 `generated.py`는 **기계로 읽을 수 있는 스키마**를 품고 있다. 각 클래스의 `_prop_map_get_`/`_prop_map_put_` 딕셔너리와 `InvokeTypes(...)` 인자 명세에 dispid·VT 타입·in/out/optional 플래그가 전부 들어 있다. 이 스키마로부터 타입 정보를 **재구성**할 수 있다.
- 권장 설계는 **3계층 + 코드 생성기**:
  1. **L0 generated.py** — 동결된 런타임 트랜스포트. 직접 타이핑에 쓰지 않는다.
  2. **L1 타입 경계** — generated.py의 prop map에서 기계 생성한 `.pyi` 스텁 + enum. dispatch 그래프와 VT→Python 매핑을 복원해 strict 통과.
  3. **L2 Pythonic 래퍼** — 손으로 큐레이션한 `Hwp` 파사드, 타입 파라미터셋 빌더, 도메인 객체(`Document`/`Range`/`Table`…), 예외 계층, 단위 변환.
  - **코드 생성기**가 L1 스텁과 L2 스캐폴딩(enum, 파라미터셋 빌더)을 한 소스(prop map)에서 함께 뽑아내, HWP 버전이 바뀌어도 문자열 네임스페이스가 어긋나지 않게 한다.

---

## 1. `generated.py`의 정체

### 1.1 makepy가 하는 일

`win32com.client.makepy`는 COM 서버(`HWPFrame.HwpObject`, CLSID `{2291CF00-64A1-4877-A9B4-68CFE89612D6}`)에 박혀 있는 **타입 라이브러리**를 읽어, 각 COM 인터페이스를 파이썬 클래스로 1:1 번역한다. 평소엔 `win32com/gen_py/` 캐시에 떨어지지만, 이 프로젝트는 그 산출물을 저장소에 **벤더링**해 `generated.py`로 고정했다.

파일 상단(`L7-21`)이 출처를 그대로 보여준다:

```python
makepy_version = "0.5.01"
python_version = 0x30C05F0           # 3.12.x
CLSID = IID("{7D2B6F3C-1D95-4E0C-BF5A-5EE564186FBC}")   # TypeLib GUID
MajorVersion = 1; MinorVersion = 0
```

즉 이 파일은 "직접 작성한 라이브러리"가 아니라 **타입 라이브러리의 파생물**이다. 우리가 손대야 할 대상은 이 파일이 아니라 그 *위에 얹는* 계층이다.

### 1.2 런타임 호출 메커니즘

모든 클래스는 `DispatchBaseClass`를 상속하고, 두 가지 방식으로 COM을 호출한다.

**메서드** — `InvokeTypes`로 직접 디스패치:

```python
def Execute(self, actname=..., pVal=...):           # HAction, L74
    return self._oleobj_.InvokeTypes(
        15001,        # dispid
        LCID, 1,      # invoke kind: 1=METHOD, 2=PROPERTYGET, 4=PROPERTYPUT
        (11, 0),      # 반환 타입: (VT_BOOL, flags)
        ((8, 1), (9, 1)),   # 인자 명세: (VT_BSTR, IN), (VT_DISPATCH, IN)
        actname, pVal)
```

**속성** — Python `@property`가 아니라 런타임 딕셔너리 룩업:

```python
_prop_map_get_ = {                                  # HAICommand, L38
    #  name           : (dispid, invkind, retType, argTypes, name, ?)
    "CommandID":        (28703, 2, (3, 0),  (), "CommandID", None),
    "HSet":             (1,     2, (9, 0),  (), "HSet",      None),
}
_prop_map_put_ = { "CommandID": ((28703, LCID, 4, 0), ()), ... }
```

`pset.CommandID`는 `DispatchBaseClass.__getattr__`가 `_prop_map_get_`를 뒤져 동적으로 처리한다. **여기에 핵심 문제가 있다 — 이 속성들은 정적으로 존재하지 않는다.** 타입 체커 눈에는 `DispatchBaseClass`에 `CommandID`라는 멤버가 없다.

### 1.3 VT 타입 코드 (스텁 생성의 근거)

prop map과 인자 명세에 박힌 정수들은 전부 COM VARTYPE/PARAMFLAG다. 이것이 타입 복원의 1차 자료다.

| VT 코드 | 의미 | Python 타입 |
|--------:|------|-------------|
| 3 | `VT_I4` | `int` |
| 5 | `VT_R8` | `float` |
| 8 | `VT_BSTR` | `str` |
| 9 | `VT_DISPATCH` | **해당 인터페이스 클래스** |
| 11 | `VT_BOOL` | `bool` |
| 12 | `VT_VARIANT` | `Any` (또는 `int\|str\|float\|bool`) |
| 13 | `VT_UNKNOWN` | `object` |
| 18 / 19 | `VT_UI2` / `VT_UI4` | `int` |
| 24 | `VT_VOID` | `None` |
| 16384 (`0x4000`) | `VT_BYREF` 비트 | out 파라미터 |

예: `16387 = 16384 | 3` → `VT_BYREF | VT_I4`, 즉 **out 파라미터(int)**. `GetPos`(`L12015`)·`GetSelectedPos`(`L12053`)가 `(16387, 2)`를 써서 결과를 튜플로 돌려주는 패턴이 이것이다.

인자 명세 둘째 값은 PARAMFLAG다: `1=IN`, `2=OUT`, `16(0x10)=OPTIONAL`. 따라서 `AutoSpacing`(`L11672`)의 `((3,16),(12,16),(12,16))`는 "선택 인자 3개"를 뜻한다. **이 플래그까지 읽으면 시그니처의 필수/선택/out 여부를 정확히 복원할 수 있다.**

---

## 2. 클래스 분류학 (263개 인터페이스)

263개를 무작정 보면 압도되지만, 실제로는 6개 가족으로 또렷이 나뉜다.

### A. 루트 애플리케이션 객체 — `IHwpObject` (`L11658`)
신(god) 객체. **메서드 ~200개 + 속성 ~35개**(`_prop_map_get_` `L13146`). `Dispatch("HWPFrame.HwpObject")`가 반환하는 바로 그것이며, coclass `HwpObject`(`L16534`)가 이 인터페이스를 기본 인터페이스로 묶는다. 거의 모든 자동화의 진입점.

주요 속성으로 다른 가족들의 진입점이 나온다:
`HAction`(20005), `HParameterSet`(20004), `XHwpDocuments`(20002), `XHwpWindows`(20003), `XHwpMessageBox`(20001), `Application`(20000), `CharShape`/`ParaShape`/`CellShape`, `HeadCtrl`/`LastCtrl`/`CurSelectedCtrl` 등.

### B. 액션 서브시스템
- `HAction` (`L68`) — `Execute/GetDefault/PopupDialog/Run`, **문자열 액션명 + 파라미터셋**으로 동작.
- `IDHwpAction` (`L11385`) — 더 저수준의 `CreateSet/Execute/Run` + `ActID`/`SetID` 속성.

### C. 파라미터셋 서브시스템 (가장 큰 가족, ~210개)
- `HParameterSet` (`L7459`) — **순수 네임스페이스/레지스트리**. 메서드가 `__iter__`뿐이고, 나머지는 전부 get 속성(`L7465`)으로 H-접두 파라미터셋 클래스를 dispatch(`(9,0)`)로 돌려준다.
- `H*` 파라미터셋 클래스 ~210개 (`HCharShape` `L1453`, `HParaShape` `L7351`, `HFindReplace` `L4305`, `HTableCreation` `L10404`, `HInsertText` `L5923` …) — 각각 **구조체/DTO**다: `CreateItemArray` 메서드 + `HSet` 속성(백킹 `IDHwpParameterSet`) + 타입 붙은 필드 prop map.
- `IDHwpParameterSet` (`L11553`) / `IDHwpParameterArray` (`L11487`) — 범용 저수준 컨테이너(`Item/SetItem/Clone/Merge/CreateItemSet`…), itemid 문자열로 인덱싱.
- `HSet` (`L9303`), `HArray` (`L260`) — 범용 set/array.

> 263개 중 ~210개가 이 가족(파라미터셋 DTO)이다. 즉 **클래스 수의 80%가 "필드 묶음"이고, 이들은 prop map만 읽으면 완전히 기계 생성 가능하다.**

### D. "X" 객체 모델 (`IXHwp*`) — Office/VBA 스타일 OO API
컬렉션+아이템 쌍과 OO 내비게이션을 제공하는, 액션과는 **별개의 병렬 API**:
`IXHwpDocuments`/`IXHwpDocument` (`L13715`/`L13563`), `IXHwpSelection` (`L15386`), `IXHwpRange` (`L15004`), `IXHwpFind` (`L13789`), `IXHwpCharacterShape`/`IXHwpParagraphShape`, `IXHwpPrint`, `IXHwpWindows`/`IXHwpWindow`, 폼 컨트롤(`IXHwpForm*`), 툴바(`IXHwpToolbar*`), `IXHwpSummaryInfo`, `IXHwpTab(s)`. `IHwpObject`의 `XHwp*` 속성으로 진입한다.

### E. 컨트롤 코드 / 기타
`IDHwpCtrlCode` (`L11441`) — 문서 내 컨트롤 객체를 `Next`/`Prev`/`GetAnchorPos`로 순회.

### F. 이벤트 싱크
`IHwpObjectEvents` (`L13196`), `_DIHwpObjectEvents` (`L16449`) — connection point 싱크(`OnDocumentAfterOpen`, `OnQuit` 등). coclass의 `coclass_sources`(`L16537`)에 연결.

---

## 3. 세 가지 자동화 관용구 (설계의 핵심 통찰)

HWP 자동화는 **하나의 루트 객체에 세 가지 프로그래밍 모델**이 겹쳐 있다. 래퍼 설계가 어렵고 또 가치 있는 이유가 여기 있다.

### 관용구 A — 액션 + 파라미터셋 (가장 지배적, "네이티브 HWP" 방식)

```python
# 단순 액션
hwp.Run("MoveDocBegin")                      # IHwpObject.Run, L12792

# 파라미터 있는 액션: GetDefault로 기본셋 받기 → 필드 수정 → Execute
pset = hwp.HParameterSet.HInsertText         # HInsertText dispatch 반환
hwp.HAction.GetDefault("InsertText", pset.HSet)
pset.Text = "안녕하세요"
hwp.HAction.Execute("InsertText", pset.HSet)
```

여기서 **액션명 `"InsertText"`** 와 **파라미터셋명 `"HInsertText"`** 는 *서로 다른 문자열 네임스페이스*인데 수동으로 동기화해야 한다. 게다가 `pset.Text`는 동적 디스패치다. **세 개의 문자열(액션명·셋명·필드명)이 전부 stringly-typed이고 서로 묶여 있지 않다 — 이것이 최대 풋건이다.**

### 관용구 B — `IHwpObject` 직접 메서드
```python
hwp.MovePos(...); hwp.GetText(); hwp.SaveAs(path, fmt, arg)
```

### 관용구 C — X 객체 모델 (OO)
```python
doc = hwp.XHwpDocuments.Item(0)
rng = doc.XHwpRange         # MoveDocumentEnd/Copy/Cut/Erase ...
```

> **설계 함의:** L2 래퍼는 세 관용구를 *하나의 일관된 타입 인터페이스*로 통합해야 한다. 특히 관용구 A의 (액션명, 셋명, 필드) 삼중 결합을 단일 타입 객체로 봉인하는 것이 타입 안전성의 최대 이득이다.

---

## 4. 타입 안전성 문제 진단

`generated.py`가 strict 모드에서 왜 무력한지 — 원인별로:

1. **Dispatch 타입 소거 (가장 치명적).** COM 객체를 반환하는 모든 메서드/속성은 `(9,0)`으로만 표기되고, 코드는 맨 `Dispatch(ret, ...)`(예: `CreateAction` `L11744`)로 돌려준다. 그래서 `hwp.HParameterSet`은 정적으로 `HParameterSet`이 아니라 일반 `Any`다. **263개 클래스를 잇는 dispatch 그래프가 통째로 소실된다.** `hwp.HParameterSet.HCharShape.Bold` 같은 체이닝은 전부 `Any → Any → Any`.

2. **메서드 반환 무표기.** 모든 메서드가 `return self._oleobj_.InvokeTypes(...)`이고 그 정적 타입은 `Any`. `-> int/str/bool` 같은 어노테이션이 한 곳도 없다.

3. **속성이 정적으로 부재.** §1.2처럼 필드는 `_prop_map_get_` 런타임 룩업이다. basedpyright strict는 `pset.Text`를 전부 `reportAttributeAccessIssue`로 본다.

4. **Variant 블랙홀.** `Item()`(`L11600`)은 `(12,0)` = `VT_VARIANT` → `Any`. 범용 set/array 접근이 완전 무타입.

5. **Stringly-typed 전반.** 액션명(`Run("InsertText")`), 파라미터셋 itemid/필드명, 그리고 **enum 대용 매직 정수**(`SaveAs(..., Format, ...)`, `Clear(option)` 등). 이 TypeLib은 enum을 COM enum이 아니라 평범한 `int`/`VARIANT`로 인코딩해서, makepy가 enum 클래스를 만들지 않았다. → 오타·잘못된 값이 **런타임에만** 터진다.

6. **out 파라미터의 sentinel 시그니처.** `GetPos`/`GetSelectedPos`는 `pythoncom.Missing` 기본값 + byref out으로 튜플을 반환. 무엇이 입력이고 무엇이 출력인지 시그니처만으론 알 수 없다.

7. **`Any` 전파.** 루트가 동적이므로 모든 후속 호출이 `Any`로 오염되어 strict 모드 전체가 사실상 꺼진다.

> **결론:** `generated.py`를 직접 import해서 쓰는 한 타입 안전성은 불가능하다. 타입은 **별도 계층에서 재구성**해야 하며, 다행히 그 재료(prop map + VT 코드 + PARAMFLAG)가 파일 안에 전부 있다.

---

## 5. 제안 설계 — 3계층 + 코드 생성기

```
┌─────────────────────────────────────────────────────────────┐
│  사용자 코드 (strict 타입체크 대상)                          │
└───────────────▲─────────────────────────────────────────────┘
                │ Pythonic·타입 안전 API
┌───────────────┴─────────────────────────────────────────────┐
│  L2  hwp_automation/   (손 큐레이션)                         │
│   • Hwp 파사드 (생명주기/보안모듈/컨텍스트매니저)            │
│   • 타입 파라미터셋 빌더  (액션명+셋명+필드 봉인)            │
│   • 도메인 객체: Document / Selection / Range / Table / Cell │
│   • enum (Action, SaveFormat, …)  • 예외 계층  • 단위 변환   │
└───────────────▲─────────────────────────────────────────────┘
                │ 타입 있는 호출 (cast 경계)
┌───────────────┴─────────────────────────────────────────────┐
│  L1  타입 경계  (코드 생성)                                  │
│   • generated.pyi  — VT→Python, dispatch 그래프 복원         │
│   • Protocol/enum  — prop map에서 기계 생성                  │
└───────────────▲─────────────────────────────────────────────┘
                │ 동적 디스패치 (Any)
┌───────────────┴─────────────────────────────────────────────┐
│  L0  generated.py  (동결된 makepy 트랜스포트)                │
└─────────────────────────────────────────────────────────────┘
        ▲ 코드 생성기가 L0 prop map을 읽어 L1/L2 스캐폴딩 산출
```

### L0 — `generated.py` (동결)
- 런타임 트랜스포트로만 취급. 손으로 수정 금지. 재생성 시 makepy 버전을 핀(`makepy_version`)해 재현 가능하게.
- **import 규칙:** L2 비즈니스 코드는 L0의 클래스를 *타이핑 목적으로* import하지 않는다(전부 `Any`니까). 오직 L1 스텁/파사드 경계에서만 접근.

### L1 — 타입 경계 (코드 생성)

두 산출물:

1. **`generated.pyi` 스텁.** prop map과 `InvokeTypes` 명세를 파싱해 진짜 타입을 가진 스텁을 생성:
   - 속성: `_prop_map_get_`/`put_`의 VT → 실제 타입. `(9,0)`은 dispid를 `HParameterSet`의 매핑과 대조해 **구체 클래스**로 해석(`HCharShape` 등). → dispatch 그래프 복원.
   - 메서드: 인자 VT+PARAMFLAG로 시그니처(필수/선택/out) 복원, 반환 VT로 `-> T`.
   - 결과: `hwp.HParameterSet.HCharShape`가 정적으로 `HCharShape`가 되고 strict가 살아난다.

2. **enum/Protocol.** 액션·셋 이름 집합을 enum으로(아래 L2와 공유).

> **런타임·정적 일치 핵심:** makepy 클래스는 `gencache.EnsureDispatch("HWPFrame.HwpObject")`로 인스턴스화해야 *실제로* 이 클래스 인스턴스가 된다. 단순 `Dispatch(...)`는 late-bound `CDispatch`를 줘서 스텁과 어긋난다. **파사드는 `EnsureDispatch`로 바인딩**해 정적 타입과 런타임 타입을 일치시킨다.

### L2 — Pythonic 타입 래퍼 (실제 라이브러리)

#### (a) `Hwp` 파사드 — 생명주기
```python
class Hwp:
    def __init__(self, *, visible: bool = False, register_security: bool = True) -> None: ...
    def __enter__(self) -> "Hwp": ...
    def __exit__(self, *exc: object) -> None: ...   # Quit 보장
```
- `EnsureDispatch` 바인딩, 보안 모듈 등록(`RegisterModule("FilePathCheckerModule", ...)` `L12668`)으로 파일 열기/저장 보안 대화상자 억제, 종료 시 `Quit`(`L12643`).

#### (b) 타입 파라미터셋 빌더 — **최대 이득**
관용구 A의 삼중 문자열 결합을 단일 타입 객체로 봉인:

```python
@dataclass
class InsertText(ParameterAction):
    action: ClassVar[str] = "InsertText"     # 액션명
    pset:   ClassVar[str] = "HInsertText"    # 셋명 (생성기가 prop map과 대조 검증)
    text: str = ""

    def _apply(self, raw: HInsertText) -> None:   # 필드도 타입 검증됨
        raw.Text = self.text

# 사용
hwp.execute(InsertText(text="안녕하세요"))
```
`Hwp.execute`가 `GetDefault → _apply → Execute`를 캡슐화. 이로써 액션명·셋명·필드명이 **하나의 타입 객체**로 묶여 드리프트가 불가능해진다. 이 빌더들은 prop map에서 **생성기가 스캐폴딩**한다(§6).

#### (c) 도메인 객체
`Document`, `Selection`, `Range`, `Table`/`Cell`, `Field`, `CharShape`, `ParaShape` 등 — 세 관용구(A/B/C)를 가리고 일관된 타입 뷰 제공. 예: `Range.move_document_end()`(C), `doc.insert_text(...)`(A), `doc.save_as(path, SaveFormat.PDF)`(B+enum).

#### (d) enum
매직 정수·액션명을 `enum.StrEnum`/`IntEnum`으로. 가장 값싼 타입 안전 이득.
```python
class Action(StrEnum): INSERT_TEXT = "InsertText"; MOVE_DOC_BEGIN = "MoveDocBegin"; ...
class SaveFormat(StrEnum): HWP = "HWP"; PDF = "PDF"; ...
```
액션명 집합은 prop map/문서에서 생성하고, 값(enum 멤버 정수)은 HWP 문서를 근거로 큐레이션.

#### (e) 예외 계층 & 경계 캐스팅
- `pythoncom.com_error`를 `HwpError` 계층으로 변환(메시지/HRESULT 보존).
- Variant/Dispatch 반환은 파사드 경계에서 `typing.cast` + `TypeGuard` 헬퍼로 좁혀, 사용자 코드엔 `Any`가 새지 않게.

#### (f) 단위 변환
API가 HWPUNIT을 광범위하게 쓴다(`MiliToHwpUnit` `L12464`, `PointToHwpUnit` `L12593`). `Mm`/`Pt`/`HwpUnit` 타입 래퍼 + 변환 함수로 단위 혼동을 타입으로 차단.

---

## 6. 코드 생성기 — 설계의 린치핀

263개(특히 ~210개 파라미터셋)를 손으로 유지하는 건 비현실적이다. 다행히 prop map은 **기계 가독 스키마**다. 생성기 하나로 다음을 한 소스에서 뽑는다:

- **입력:** `generated.py`의 `_prop_map_get_/put_` + `InvokeTypes` 인자 명세. 메서드 인자의 VT·in/out/optional 플래그는 `pythoncom.LoadTypeLib`로 보강 가능하다. **단 PoC 반증(부록 B): TypeLib도 dispatch 반환을 전부 generic `(9,0)`으로만 선언하므로, dispatch 그래프 복원에는 TypeLib이 도움이 되지 않는다 — 이름 휴리스틱 + 수동 오버라이드가 유일 경로.**
- **출력:**
  1. `generated.pyi` (L1) — VT→Python 매핑, dispatch 그래프(이름 휴리스틱 + 수동 오버라이드 테이블), 시그니처 복원.
  2. enum 스캐폴딩 — 액션·셋 이름 집합.
  3. 파라미터셋 빌더 스켈레톤 (L2) — 각 `H*` 셋의 필드를 dataclass 필드로, **셋명·필드명을 prop map과 대조 검증**.
- **효과:** HWP 버전업으로 `generated.py`를 재생성해도, 생성기를 다시 돌리면 L1/L2 스캐폴딩이 동기화되고 **문자열 네임스페이스 드리프트가 컴파일 타임(타입체크 타임)에 잡힌다.**

> 큐레이션이 필요한 부분(enum 정수 값, 도메인 객체의 Pythonic 메서드)과 순수 기계 생성 부분(스텁·필드 매핑)을 분리하는 것이 유지보수의 관건이다.

---

## 7. 횡단 관심사

| 관심사 | 방침 |
|--------|------|
| **바인딩** | `gencache.EnsureDispatch`로 early-binding 강제 → 스텁과 런타임 타입 일치. |
| **생명주기** | 컨텍스트 매니저로 종료 보장. **런타임 관찰(부록 C): `Quit()`만으로 `Hwp.exe`가 잔존할 수 있어, 종료 확인 + 프로세스 강제 종료 폴백이 필요.** 보안 모듈 등록으로 파일 IO 대화상자 억제. |
| **에러** | `com_error` → `HwpError` 계층(HRESULT/메시지 보존). 액션 실패(`Execute`가 `False` 반환) 명시 처리. |
| **out 파라미터** | `GetPos`류는 입력 인자를 숨기고 `tuple[int,int,int]` 등 명시 반환 타입의 래퍼로 감싼다. |
| **단위** | HWPUNIT/㎜/pt 타입 분리 + 변환 헬퍼. |
| **스레딩/COM 아파트먼트** | 단일 STA 가정 문서화. 필요 시 `pythoncom.CoInitialize` 래핑. |

---

## 8. 테스트 전략

COM 호출은 **Windows + HWP 설치**가 필요하므로 계층 분리가 곧 테스트 가능성이다.

- **순수 단위 테스트(OS 무관):** enum, 단위 변환, 파라미터셋 빌더의 `_apply` 로직, 예외 변환. `_oleobj_`를 목으로 주입해 `InvokeTypes` 호출 인자(dispid·VT·값)를 검증.
- **통합 테스트(Windows 게이트):** 실제 HWP 인스턴스. `pytest` 마커(`@pytest.mark.integration`)로 분리, 로컬/Windows CI에서만 실행.
- `pyproject.toml`이 이미 `tests`를 basedpyright `exclude`(`L68`)에 둔 것과 정합. 단, 목 기반 단위 테스트는 타입 검증 대상으로 포함을 검토.

---

## 9. 단계별 로드맵

1. **L1 스텁 생성기 PoC** — `generated.py` 파싱 → 한두 클래스(`IHwpObject`, `HParameterSet`, `HCharShape`)의 `.pyi` 생성. dispatch 그래프 복원이 strict에서 통하는지 검증.
2. **`Hwp` 파사드 + 생명주기** — `EnsureDispatch` 바인딩, 컨텍스트 매니저, 보안 모듈, 예외 계층. 최소 동작(열기/저장/텍스트 삽입).
3. **enum + 파라미터셋 빌더 생성기 확장** — 자주 쓰는 액션 ~20개부터.
4. **도메인 객체** — `Document`/`Range`/`Table` 등 점진 추가.
5. **전 클래스 스텁 자동화 + CI 타입체크 게이트** — strict 통과를 머지 조건으로.

---

## 10. 리스크 / 미해결 질문

- **enum 값 출처:** TypeLib이 enum을 정수로 인코딩 → 멤버 값은 HWP 공식 문서/예제에서 큐레이션해야 하며 자동 검증이 어렵다.
- **`gencache` vs 벤더링 충돌:** `EnsureDispatch`는 자체 `gen_py` 캐시를 만든다. 벤더링한 `generated.py`와 정합시킬지(캐시 경로 고정/주입) 결정 필요.
- **Variant 반환의 실제 런타임 타입:** `(12,0)` 반환이 문맥마다 int/str/object로 갈린다 → 경계 캐스팅을 어디까지 신뢰할지.
- **dispatch 그래프 복원 소스(PoC로 확정):** prop map·TypeLib 어디에도 dispatch 반환의 구체 타입이 없다. 복원은 **런타임 introspection 실측 + 수동 오버라이드**가 1차 소스다. 이름 휴리스틱은 초안용일 뿐 — 런타임 검증(부록 C) 결과 16개 중 5개만 정답이었고, `CharShape→HCharShape` 같은 **그럴듯한 오답**이 거짓 타입 안전(정적 통과·런타임 실패)을 만든다. 런타임 introspection을 생성 파이프라인의 필수 단계로 둔다.
- **버전 호환:** HWP 버전마다 dispid/필드가 달라질 수 있어, 생성기 재실행 + 스텁 diff를 릴리스 절차에 포함해야 한다.

---

### 부록 A — 규모 지표
- `DispatchBaseClass` 인터페이스: **263개** (이 중 ~210개가 `H*` 파라미터셋 DTO)
- coclass: `HwpObject` 1개 / 이벤트 싱크: 2개
- `IHwpObject`: 메서드 ~200 + 속성 ~35
- 의존성: `pywin32>=312`, Python `>=3.12` / 타입체크: `basedpyright` **strict** + `types-pywin32`

---

### 부록 B — PoC 결과 (2026-06-10)

검증 경로: `IHwpObject → HParameterSet → HCharShape → .Bold` — "prop map 기반 `.pyi` 스텁이 strict에서 dispatch 그래프를 복원하는가".

**검증된 것**
- ✅ **타입 흐름(긍정):** 생성 스텁으로 `reveal_type`이 `char→HCharShape`, `char.Bold→int`, `char.FaceNameHangul→str`을 정확히 추론. `0 errors`.
- ✅ **오류 검출(부정):** 오타 필드(`char.Bld`)·잘못된 대입(`str = char.Bold`)·없는 dispatch(`HParameterSet.HNope`)가 모두 strict 에러로 잡힘.
- ✅ **스칼라 필드:** VT 매핑으로 `HCharShape` 68필드 전부 int/str/float로 타입화.
- 📊 **L0 정량화:** `generated.py`를 그대로 strict 검사 시 **5737 errors** → `.pyi` 스텁으로 가리는 것이 필수.

**휴리스틱 적중률 (dispatch 그래프 복원)**

| 호스트 | 적중 | 비고 |
|--------|------|------|
| `HParameterSet → H*` | **223/223** | 속성명 == 클래스명. 완전 복원 |
| `IHwpObject` 진입점 | **9/16** | `H`/`I` 접두사 규칙 적용 후 (규칙 전 2/16) |
| `IHwpObject` MISS | 7개 | `HeadCtrl`·`LastCtrl`·`CurSelectedCtrl`·`ParentCtrl`(컨트롤 코드), `Application`·`CellShape`·`XHwpODBC` |

**반증된 가정**
- ❌ **"TypeLib 직접 읽기로 완전 복원"** — 불가. `pythoncom.LoadTypeLib` 확인 결과 HIT·MISS 무관하게 **모든** dispatch property가 `(9, 0, None)` = generic `VT_DISPATCH`로 선언됨. 구체 타입은 TypeLib 원본에 존재하지 않음.

**다음 단계**
1. 휴리스틱 정확성을 실제 HWP 런타임(`EnsureDispatch` + `type()`)으로 검증.
2. 생성기를 전 클래스로 확장(메서드 시그니처 포함).
3. MISS 7개 수동 오버라이드 테이블 작성.

**PoC 자산:** `tools/genstub.py` (재실행 가능한 스텁 생성기 씨앗).

---

### 부록 C — 런타임 휴리스틱 검증 결과 (2026-06-10)

`EnsureDispatch`로 실제 HWP를 띄워 `type(obj).__name__`(win32com이 반환 객체의 실제 CLSID로 결정 = ground truth)을 실측.

> **결론: 이름 휴리스틱은 그럴듯한 오답을 낸다. dispatch 그래프 복원의 1차 소스는 런타임 introspection이어야 한다.**

**IHwpObject 진입점 dispatch 속성 — 휴리스틱 vs 런타임 실측**

| 속성 | 휴리스틱 예측 | 런타임 실제 | 판정 |
|------|---------|------------|------|
| `HParameterSet` | HParameterSet | HParameterSet | ✅ |
| `HAction` | HAction | HAction | ✅ |
| `XHwpDocuments` | IXHwpDocuments | IXHwpDocuments | ✅ |
| `XHwpWindows` | IXHwpWindows | IXHwpWindows | ✅ |
| `XHwpMessageBox` | IXHwpMessageBox | IXHwpMessageBox | ✅ |
| `CharShape` | HCharShape | **IDHwpParameterSet** | ❌ 오답 |
| `ParaShape` | HParaShape | **IDHwpParameterSet** | ❌ 오답 |
| `EngineProperties` | HEngineProperties | **IDHwpParameterSet** | ❌ 오답 |
| `ViewProperties` | HViewProperties | **IDHwpParameterSet** | ❌ 오답 |
| `HeadCtrl` | (MISS) | IDHwpCtrlCode | — |
| `LastCtrl` | (MISS) | IDHwpCtrlCode | — |
| `Application` | (MISS) | IHwpObject (자기참조) | — |
| `CellShape` | (MISS) | IDHwpParameterSet \| None¹ | — |
| `CurSelectedCtrl` | (MISS) | IDHwpCtrlCode \| None¹ | — |
| `ParentCtrl` | (MISS) | IDHwpCtrlCode \| None¹ | — |
| `XHwpODBC` | (MISS) | CDispatch (= Any)² | — |

¹ 빈 문서라 `None` 관측. 타입은 컨텍스트 의존(표 안/컨트롤 선택 시 실체화) → `T | None`.
² gen_py에 클래스 미존재 → generic `CDispatch`. `Any`로 둘 수밖에 없음.

**휴리스틱 정답률: 16개 중 5개(31%).** 4개는 `H*` 오답(실제 `IDHwpParameterSet`), 7개는 MISS.

**거짓 안전 위험 실증:** 휴리스틱대로 `hwp.CharShape: HCharShape`로 타이핑하면 `hwp.CharShape.Bold`가 strict를 통과하지만, 런타임 객체는 `IDHwpParameterSet`(필드를 itemid 문자열로 접근)이라 `.Bold`가 없어 **런타임 실패**. → 정적 타입이 거짓말을 함.

**확정 사실**
- ✅ `HParameterSet → H*` 223개: 런타임에서도 **223/223 일치**. 파라미터셋 빌더의 기반으로 신뢰.
- `CharShape`/`ParaShape` 등 "현재 상태 조회" 속성은 generic `IDHwpParameterSet` 반환 — 타입 붙은 뷰(`HCharShape`)는 `HParameterSet.HCharShape`로만 얻는다. **둘은 별개 객체.**

**설계 반영:** dispatch 그래프 복원 = ① 런타임 introspection 실측(루트/호스트 객체) → ② 오버라이드 테이블 → ③ `HParameterSet→H*`는 정적 휴리스틱(100%) → ④ generic은 `Any`/`T|None`. 이름 휴리스틱은 초안 생성에만 쓰고 반드시 런타임 실측으로 교정.

**PoC 자산:** `tools/probe_runtime.py`.

---

### 부록 D — HWP 런타임 제약 + L2 파사드 PoC (2026-06-10)

`EnsureDispatch` 기반 파사드 + `InsertText` 빌더 PoC에서 실측한 HWP COM 동작 제약. 라이브러리 전반에 영향한다.

| 제약 | 실측 | 대응 |
|------|------|------|
| 텍스트 추출 인코딩 | `GetTextFile("TEXT")`는 win32com에서 cp949 손실(한글 깨짐, len 23 vs 16) | **`GetTextFile("UNICODE")` 고정** |
| 콜드 스타트 | `EnsureDispatch` ~2.3초 | 단일 인스턴스 재사용 |
| attach 불가 | `GetActiveObject` → `MK_E_UNAVAILABLE`(HWP가 ROT 미등록) | 콜드 회피 불가 → 세션 재사용 필수 |
| 종료 잔존 | `Quit()` 후 `Hwp.exe` 잔존 | '우리가 띄운' PID만 `taskkill` 폴백 |
| 종료 RPC | `Quit()`이 COM을 즉시 끊어 `RPC_S_CALL_FAILED`(0x800706be) | `com_error` suppress(정상), 테스트는 `-p no:faulthandler` |

**lifecycle 결정:** attach 불가 + 비싼 콜드 스타트 → **싱글톤 재사용**이 옳다(기존 코드 의도와 일치). `with`는 옵션, `__del__`은 안전망, 정리는 `close()`가 결정적으로 수행. `with`의 시작 비용 우려는 "세션 단위로 한 번" 쓰면 명시적 방식과 동일.

**타입 안전 전략:** `generated.py`(strict 5737 errors)는 import하지 않고, 파사드가 쓰는 COM 표면만 `Protocol`로 정의(`hwp_automation/_com.py`)한 뒤 `cast`. 사용자 코드·빌더는 100% strict 통과, unsafe COM 경계는 파사드 내부에 격리. `generated.py`는 basedpyright/ruff에서 임시 제외(stub 자동 생성 전까지).

**빌더 패턴:** `ParameterAction[TSet: HasHSet]`(PEP 695) 추상 베이스가 `select`(레지스트리에서 셋 추출)+`fill`(필드 설정)을 강제. 액션 ID·셋·필드가 단일 타입 객체로 봉인되어 문자열 드리프트 불가. `hwp.execute(InsertText(text=...))`로 `GetDefault→fill→Execute` 캡슐화.

**검증 결과:** basedpyright strict **0 errors**, ruff clean, round-trip 통합 테스트 **PASS**(`InsertText`→`GetTextFile("UNICODE")` 일치), HWP 프로세스 누수 없음.

**산출물:** `hwp_automation/{_com.py, actions.py, core/hwp.py}`, `tests/test_insert_text.py`.

---

### 부록 E — 타입 전략 결정: generated.py는 참고용 (2026-06-10)

PoC 후 방향 확정. **`generated.py`는 vendored 참고 카탈로그(어떤 액션·셋·필드·dispid가 존재하는지 조회용)로만 두고, 타입 소스로 삼지 않는다.** §5의 L1(`generated.pyi` 전체 자동 생성)은 **폐기**한다.

- **정식 타입 경계 = 손으로 작성·확장하는 `hwp_automation/_com.py`의 Protocol.** 실제 사용하는 COM 표면만 명시적으로 타입화하고, 새 액션·필드는 `generated.py`를 참고해 Protocol에 추가한다.
- **근거:** ① `generated.py`는 strict 5737 errors이고 dispatch 그래프 복원에 런타임 오버라이드가 필요(부록 B·C) — 전체 stub 유지비용이 크다. ② Protocol 경계는 작고 통제 가능하며, structural typing이라 런타임 객체와 구조만 맞으면 된다. ③ 카탈로그 조회로 충분하다.
- **영향:** §6 코드 생성기는 (선택적) Protocol 스캐폴딩 보조로 격하. §9 로드맵의 L1 전체 stub 단계는 삭제. `tools/genstub.py`·`tools/probe_runtime.py`는 PoC 기록으로만 보존.

---

### 부록 F — action_id 검증 1차: 공식 문서 대조 (2026-06-10)

223개 빌더의 `action_id`(셋명 − H 추정값)를 두 단계로 검증했다.

**1단계 — 런타임 GetDefault 전수 검증** (`tools/_validate_actions.py`, `tools/_validate_result.json`):

- 유효 59 / 의심 164. 그러나 **GetDefault 반환값은 음성 증거로 쓸 수 없음이 판명** —
  공식 문서에 실재하는 액션(`DropCap`, `CellBorderFill`, `Sort` 등)도 컨텍스트(표 안/블록 선택)가
  없으면 False를 반환한다. True는 "액션 존재"의 강한 증거지만 False는 무정보.

**2단계 — 한컴 공식 문서 대조** (사용자 제공 PDF 3종 → `tools/_action_table.json` 추출):

- **ActionObject.pdf**: 공식 액션 테이블 (액션 ID ↔ 파라미터셋, 2005). `TableCreate→TableCreation`처럼
  액션명 ≠ 셋명인 케이스가 전부 명시되어 추정 오류의 1차 교정 근거.
- **ParameterSetObject.pdf** (2010): 셋 정의. "GetPos API에서 사용" 류의 **조회/API/이벤트 전용 셋**과
  PIT_SET 항목으로만 쓰이는 **서브셋 DTO**(HDrawLayOut 등 → HShapeObject의 ShapeDraw* 항목)를 식별.
- **HwpAutomation.pdf**: IHwpObject 메서드 레퍼런스. **`CreateAction(actid)` 성공 여부 +
  `IDHwpAction.SetID`가 액션↔셋 페어링의 런타임 ground truth 오라클**임을 확인 (p.48-49).

**판정 결과** (`tools/_builder_decisions.json`, 적용 검증 `tools/_check_decisions_applied.py`):

| 판정 | 수 | 내용 |
|------|---:|------|
| confirm | 59 | 런타임 GetDefault=True — TODO 제거 (FileOpen·FileSaveAs·MemoShape는 2005 문서와 셋 페어링 상이 주석) |
| fix | 46 | 공식 문서 액션 ID로 교정 (`TableCreation→TableCreate`, `ParaShape→ParagraphShape`, `BookMark→Bookmark`, `FindReplace→AllReplace` 등) |
| doc-keep | 7 | 문서상 실재, GetDefault=False는 컨텍스트 의존 (DropCap, CellBorderFill, Sort, Sum, HyperlinkJump, SearchAddress, SearchForeign) |
| remove | 61 | 빌더 부적합 삭제 — 조회/API/이벤트 전용 12 (HGetText, HMousePos, HAppState …) + 서브셋 DTO 49 (HDraw* 22, HForm* 속성 9, HBorderFill 계열, HPageDef …). draw.py는 전원 삭제로 파일 제거 |
| unverified | 50 | 문서(2005/2010)에 없는 신규 셋 (Bibliography*, TrackChange, CertDRM …) — 추정 유지 + TODO |

223 → **162개 빌더**. basedpyright strict 0 errors, ruff clean 유지.

**검증 2차 — CreateAction 오라클 전수 프로브** (`tools/_probe_action_pairing.py` →
`tools/_probe_result.json`, 필드 수준 보강 `tools/_probe_followup.py`):

235개(빌더 + 문서 alternates)를 `CreateAction(aid).SetID`로 조회 →
**페어링 일치 173 / 불일치 10 / CreateAction 미노출 52**.

- **CreateAction 은 완전한 오라클이 아니다 (중요).** 문서·런타임 모두 실재하는 액션
  (`SaveBlockAction`, `SearchAddress` 등)도 MISSING 으로 나온다 — Run 전용/컨텍스트
  등록 액션은 CreateAction 으로 인스턴스화되지 않는다. 따라서 **MISSING 은 "액션 없음"의
  증거가 못 된다**. MATCH(강한 양성)와 MISMATCH(실제 신호)만 신뢰한다.
- **`ItemExist` 도 스키마 오라클이 아니다.** GetDefault 가 채운 항목만 True 라
  (GetDefault=False 교훈과 동형) 빈 컨텍스트에선 대부분 False. 셋 정체성은 `SetID` 가 본다.

**10개 MISMATCH 판정·조치:**

| 액션 | 빌더 SetID 기대 | 실제 SetID | 판정·조치 |
|------|------|------|------|
| FileOpen / FileSaveAs | FileOpen/FileSaveAs | FileOpenSave | 별칭 — GetDefault 통과(검증 1차 ok), 유지 |
| FormObjInputCodeTable | FormObjInputCodeTable | CodeTable | 레지스트리명≠SetID 별칭, 유지 |
| PresentationRange | PresentationRange | Presentation | 별칭, 유지 |
| ShapeObjComment | ShapeObjComment | ShapeObject | 별칭, 유지 |
| MessageBox | HncMessageBox | MessageBox | 별칭(필드 3/4 일치), 유지 |
| **InsertChart** | OleCreation | ChartObjShape | **교정: ChartObjShape 빌더 action_id→InsertChart**, OleCreation alternates 에서 제거 |
| MacroRepeatDlg | KeyMacro | ScriptMacro | KeyMacro alternates 에서 제거 |
| MemoShape | MemoShape | SecDef | 캐논 셋 SecDef 확정(문서 일치) — 서브셋만 다룸 주석, round-trip TODO |
| SearchForeign | SearchForeign | (공백) | 파라미터셋 없는 액션 — 주석 명시(Run 충분) |

**최종: 162개 빌더.** confirm 60(ChartObjShape 승격) / unverified 49. basedpyright strict
0 errors, ruff clean. 잔여 unverified 49개는 CreateAction MISSING(오라클 한계로 무정보)이라
round-trip Execute 테스트로만 확정 가능 — 향후 통합 테스트 대상.


---

### 부록 G — Table/Cell 도메인 객체 v1 (2026-06-10)

L2 도메인 객체 1차. **실측 → 다관점 설계(3렌즈 + 심판 합성) → 게이트 프로브 → 구현**
순서로 진행했고, 통합 테스트 10종(T1~T10)이 첫 실행에 전부 통과했다.

**런타임 실측 (tools/_probe_table_result.json, _probe_table_gates_result*.json):**

| 사실 | 실측 결과 | 설계 반영 |
|------|----------|----------|
| 셀 주소 | `MoveToCell(r,c)` 0-based, 범위 밖·표 밖이면 False + **캐럿 불이동**(G3) | 경계 검사·중첩 가드·경계 스캔의 공통 전제 |
| 행/열 수 | `GetRowColCount` 무용(-1/선택 블록 크기) | MoveToCell 경계 스캔 O(r+c); `create()` 는 캐시 선적재로 면제 |
| 셀 읽기 | saveblock 은 셀 블록에서도 **표 전체 반환**(불능). `InitScan(0, 0x00FF)`+`GetText` 가 정답 | 스캔 4종은 `Hwp.get_selected_text()` 한 곳에 try/finally 봉인 |
| GetText state | 빈 셀 `[0]`, 단문단 `[2,1]`, 다문단 `[2,3,1]` — **state 3 청크가 `\r\n`+다음 문단을 포함**(G5) | 청크 연결 후 CRLF→LF 정규화 (스펙 의사코드의 수동 `\n` 삽입은 폐기) |
| 셀 지우기 | **셀 블록+Delete 는 내용을 못 지움**(G1 실패!). `MoveListBegin→MoveSelListEnd→Delete` 채택(G1' — 다문단·빈 셀 재실행 무해) | `clear_cell` 경로 고정 |
| InsertText 개행 | `"a\nb"` → `"ab"` — **개행 묵살**(G5) | 다문단 쓰기는 ValueError (조용한 데이터 손실 차단) |
| insert/delete 의미 | side 0=왼쪽/1=오른쪽/2=위/3=아래, type 0=열/1=행 — **마커 판독으로 방향까지 확정**(G2) | 모듈 내부 상수 (공개 API 는 `after: bool`) |
| 재진입 | 셀의 `(list,0,0)` 을 SetPos 로 복귀 가능. 단 **죽은 anchor 에도 SetPos 가 True 반환** 후 루트 낙하(G4) | `_focus` 2단 검증 — SetPos 반환값 불신, MoveToCell False 가 무효 핸들 검출 |
| 표 탈출 | `run("Close")` → 루트 (list 0) | `exit()` 3분기 (이 표 안→Close+검증 / 루트→no-op / 다른 표→원위치) |

**채택 API** (`domain/table.py`): `Table.create/at_caret` + `Hwp.insert_table` 슈가,
`shape`(캐시)/`refresh_shape`, `table[r,c]`(음수 인덱스)·`iter_rows`·`read_rows`/`write_rows`,
`insert_rows/cols(after=)`·`delete_row/col`, `exit()`/`with`, 셀 연산은 Table 공개 메서드
(`read_cell` 등)로 두고 `Cell` 은 좌표 커링 뷰. 도메인 모듈 cast/Any **0개**.

**execute 승격**: `Hwp.execute()` 는 Execute False 시 `HwpActionError` (3렌즈 만장일치 —
기존 호출부 전수가 assert-on-False 였음이 실증 근거). bool 이 정보인 흐름은 `try_execute()`.

**구현 중 잡힌 함정**: frozen dataclass 의 `__setattr__` 가 property setter 까지 차단 →
`cell.text = ...` 가 런타임 FrozenInstanceError. basedpyright strict 가 사전 검출 —
`__slots__` + 읽기 전용 프로퍼티로 전환.

**v1 의도적 제외**: 셀 병합/분할(격자 전제 붕괴 — `apply_at` 탈출구), 중첩 표, 본문 외
위치(머리말 등), 다문단 쓰기, 서식 도메인 API, 캐럿 자동 복원, 표 삭제/열거.

**리뷰 라운드 (3차원 발견 → 적대적 검증)**: 12건 확정 → 전부 수정. 주요: ① `create()`
중첩 가드의 캐럿 복원이 사문(저장을 이동 *후*에 수행) → 프로브 전 저장으로 교정,
② `exit()` 의 자기 표 판정이 anchor 전체 튜플 일치에 의존(같은 셀 offset 미실측 +
외부 편집 드리프트에 취약) → 양쪽을 (0,0) 으로 수렴시킨 **list id 비교**로 교체,
`_measure()` 가 anchor 도 재취득(= `refresh_shape()` 가 드리프트까지 치유),
③ 공개 셀 연산 5종이 `_normalize` 우회(음수 좌표가 COM 직행) → 전부 정규화 경유.
테스트 보강: 가드 캐럿 보존·무변이 단언·음수/범위 밖 공개 연산.

**잔존 리스크**: list id 재사용 시 stale 핸들 오명중(검출 불가 — 문서화), 외부 편집으로
표가 커진 경우 캐시 미반영(`refresh_shape()` 계약 — anchor 드리프트는 함께 치유됨),
중첩 표에서 `at_caret` 거동 미정의.

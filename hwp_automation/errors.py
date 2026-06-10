"""HWP 예외 계층.

COM 경계의 ``pythoncom.com_error`` 를 의미 있는 예외로 변환해 사용자 코드가
raw HRESULT 튜플 대신 타입화된 예외를 받게 한다.
"""

from __future__ import annotations


class HwpError(Exception):
    """모든 HWP 자동화 예외의 베이스."""


class HwpActionError(HwpError):
    """액션 실행이 실패(Execute 가 False 반환)했을 때."""

    def __init__(self, action_id: str) -> None:
        self.action_id = action_id
        super().__init__(f"액션 실행 실패: {action_id!r}")


class HwpTableError(HwpError):
    """표 도메인 전제 위반 — 핸들 무효(표 삭제), 캐럿이 표 밖, 루트 복귀 실패."""


class HwpScanError(HwpError):
    """텍스트 스캔 실패 — InitScan 실패, GetText 오류(101/102)·미지 state
    (컨트롤 진입·탈출 4/5 포함 — v1 미지원 영역)·폭주 가드."""


class HwpComError(HwpError):
    """COM 호출이 ``com_error`` 로 실패했을 때 (HRESULT·메시지 보존)."""

    def __init__(self, hresult: int | None, message: str) -> None:
        self.hresult = hresult
        self.message = message
        hr = f"0x{hresult & 0xFFFFFFFF:08X}" if hresult is not None else "?"
        super().__init__(f"COM 오류 [{hr}]: {message}")

    @classmethod
    def from_com(cls, err: BaseException) -> HwpComError:
        """``pythoncom.com_error`` 에서 HRESULT 와 설명을 추출한다.

        com_error.args 는 보통 ``(hresult, strerror, excepinfo, argerr)`` 이며
        excepinfo 가 있으면 그 안의 description 이 더 구체적이다.
        """
        args = getattr(err, "args", ())
        hresult: int | None = None
        message = str(err)
        if args:
            first = args[0]
            if isinstance(first, int):
                hresult = first
            if len(args) >= 2 and isinstance(args[1], str):
                message = args[1]
            # excepinfo: (wcode, source, description, helpfile, helpctx, scode)
            if len(args) >= 3 and isinstance(args[2], tuple) and len(args[2]) >= 3:
                desc = args[2][2]
                if isinstance(desc, str) and desc:
                    message = desc
        return cls(hresult, message)

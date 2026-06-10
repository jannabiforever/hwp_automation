"""HWP 매직 값의 타입 안전 enum.

액션·셋 이름은 빌더(actions/)가 봉인하므로, 여기서는 파사드 메서드가 받는
포맷 문자열과 매직 정수(MovePos ID·필드 옵션·편집 모드)만 다룬다.
근거: HwpAutomation.pdf (Open/SaveAs/GetTextFile/MovePos/GetFieldList).
"""

from __future__ import annotations

from enum import IntEnum, StrEnum


class FileFormat(StrEnum):
    """Open/SaveAs/Insert 의 format 인자. 시스템에 설치된 필터에 따라 가용성 상이."""

    HWP = "HWP"
    HWP30 = "HWP30"
    HWPML2X = "HWPML2X"
    HTML = "HTML"
    TEXT = "TEXT"
    UNICODE = "UNICODE"
    RTF = "RTF"
    MSWORD = "MSWORD"
    PDF = "PDF"  # SaveAs 전용(설치된 PDF 필터 필요)


class TextFormat(StrEnum):
    """GetTextFile/SetTextFile 의 format 인자.

    UNICODE 가 안전(TEXT 는 win32com 에서 cp949 손실 — design 부록 D).
    """

    HWP = "HWP"
    HWPML2 = "HWPML2"
    HTML = "HTML"
    UNICODE = "UNICODE"
    TEXT = "TEXT"


class MoveId(IntEnum):
    """MovePos 의 moveID (HwpAutomation.pdf)."""

    MAIN = 0
    CUR_LIST = 1
    TOP_OF_FILE = 2
    BOTTOM_OF_FILE = 3
    TOP_OF_LIST = 4
    BOTTOM_OF_LIST = 5
    START_OF_PARA = 6
    END_OF_PARA = 7
    START_OF_WORD = 8
    END_OF_WORD = 9
    NEXT_PARA = 10
    PREV_PARA = 11
    NEXT_POS = 12
    PREV_POS = 13
    NEXT_POS_EX = 14
    PREV_POS_EX = 15
    NEXT_CHAR = 16
    PREV_CHAR = 17
    NEXT_WORD = 18
    PREV_WORD = 19
    NEXT_LINE = 20
    PREV_LINE = 21
    START_OF_LINE = 22
    END_OF_LINE = 23
    PARENT_LIST = 24
    TOP_LEVEL_LIST = 25
    ROOT_LIST = 26
    LEFT_OF_CELL = 100
    RIGHT_OF_CELL = 101
    UP_OF_CELL = 102
    DOWN_OF_CELL = 103
    START_OF_CELL = 104
    END_OF_CELL = 105
    TOP_OF_CELL = 106
    BOTTOM_OF_CELL = 107
    SCR_POS = 200
    SCAN_POS = 201


class FieldNumber(IntEnum):
    """GetFieldList 의 number 인자 (동명 필드 식별 방식)."""

    PLAIN = 0
    NUMBER = 1
    COUNT = 2


class FieldOption(IntEnum):
    """GetFieldList/GetCurFieldName 의 option 비트 플래그 (조합 가능)."""

    NONE = 0
    CELL = 1
    CLICK_HERE = 2
    SELECTION = 4


class EditMode(IntEnum):
    """IHwpObject.EditMode."""

    READ_ONLY = 0
    NORMAL = 1
    FORM = 2
    DISTRIBUTE = 16

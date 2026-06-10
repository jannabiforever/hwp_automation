"""파라미터셋 액션 빌더 베이스.

HWP의 '액션 + 파라미터셋' 관용구(GetDefault → 필드 설정 → Execute)에서
액션 ID·셋 이름·필드를 단일 타입 객체로 봉인한다. 각 빌더는 자기 셋 Protocol을
자기 모듈에 정의하므로 모듈 간 독립적이다(병렬 작성 가능).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import ClassVar


class ParameterAction(ABC):
    """액션 빌더 베이스.

    하위 클래스는 dataclass로 구현하며, 변경할 필드만 (보통 ``T | None = None``)
    노출한다. ``Hwp.execute`` 가 ``set_name`` 으로 셋을 꺼내 ``action_id`` 로
    GetDefault 한 뒤 ``fill`` 을 호출하고 Execute 한다.
    """

    action_id: ClassVar[str]
    set_name: ClassVar[str]

    @abstractmethod
    def fill(self, pset: object) -> None:
        """GetDefault 이후 셋 필드를 채운다.

        ``pset`` 은 ``set_name`` 에 해당하는 H* 셋(런타임 COM 객체)이다. 구현은
        자기 셋 Protocol로 cast해 필드를 설정하며, None인 빌더 필드는 GetDefault
        기본값을 유지하도록 건너뛴다.
        """

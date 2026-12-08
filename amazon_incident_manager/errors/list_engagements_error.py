from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListEngagementsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListEngagementsError:
    def map(self, status_code: int, content: bytes) -> ListEngagementsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_engagements_error_mapper: Final[ErrorMapper[ListEngagementsErrorBody]] = _ListEngagementsError()

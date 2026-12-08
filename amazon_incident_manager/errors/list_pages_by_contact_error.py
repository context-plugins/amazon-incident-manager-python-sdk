from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPagesByContactErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPagesByContactError:
    def map(self, status_code: int, content: bytes) -> ListPagesByContactErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_pages_by_contact_error_mapper: Final[ErrorMapper[ListPagesByContactErrorBody]] = _ListPagesByContactError()

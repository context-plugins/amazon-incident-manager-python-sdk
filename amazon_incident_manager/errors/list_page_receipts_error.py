from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPageReceiptsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPageReceiptsError:
    def map(self, status_code: int, content: bytes) -> ListPageReceiptsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_page_receipts_error_mapper: Final[ErrorMapper[ListPageReceiptsErrorBody]] = _ListPageReceiptsError()

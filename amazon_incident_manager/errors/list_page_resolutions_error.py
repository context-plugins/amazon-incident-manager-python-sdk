from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPageResolutionsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPageResolutionsError:
    def map(self, status_code: int, content: bytes) -> ListPageResolutionsErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_page_resolutions_error_mapper: Final[ErrorMapper[ListPageResolutionsErrorBody]] = _ListPageResolutionsError()

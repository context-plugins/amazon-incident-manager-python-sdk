from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPagesByEngagementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPagesByEngagementError:
    def map(self, status_code: int, content: bytes) -> ListPagesByEngagementErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_pages_by_engagement_error_mapper: Final[
    ErrorMapper[ListPagesByEngagementErrorBody]
] = _ListPagesByEngagementError()

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DescribeEngagementErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DescribeEngagementError:
    def map(self, status_code: int, content: bytes) -> DescribeEngagementErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


describe_engagement_error_mapper: Final[ErrorMapper[DescribeEngagementErrorBody]] = _DescribeEngagementError()

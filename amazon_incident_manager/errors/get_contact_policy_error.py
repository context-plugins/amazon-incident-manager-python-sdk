from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContactPolicyErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContactPolicyError:
    def map(self, status_code: int, content: bytes) -> GetContactPolicyErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_contact_policy_error_mapper: Final[ErrorMapper[GetContactPolicyErrorBody]] = _GetContactPolicyError()

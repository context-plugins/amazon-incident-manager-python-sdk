from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetRotationOverrideErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetRotationOverrideError:
    def map(self, status_code: int, content: bytes) -> GetRotationOverrideErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_rotation_override_error_mapper: Final[ErrorMapper[GetRotationOverrideErrorBody]] = _GetRotationOverrideError()

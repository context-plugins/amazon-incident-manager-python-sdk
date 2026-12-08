from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateRotationErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateRotationError:
    def map(self, status_code: int, content: bytes) -> CreateRotationErrorBody:
        match status_code:
            case 400 | 402 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_rotation_error_mapper: Final[ErrorMapper[CreateRotationErrorBody]] = _CreateRotationError()

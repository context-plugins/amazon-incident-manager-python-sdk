from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeleteContactErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeleteContactError:
    def map(self, status_code: int, content: bytes) -> DeleteContactErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


delete_contact_error_mapper: Final[ErrorMapper[DeleteContactErrorBody]] = _DeleteContactError()

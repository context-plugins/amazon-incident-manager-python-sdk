from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UpdateContactChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UpdateContactChannelError:
    def map(self, status_code: int, content: bytes) -> UpdateContactChannelErrorBody:
        match status_code:
            case 400 | 403 | 404 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


update_contact_channel_error_mapper: Final[ErrorMapper[UpdateContactChannelErrorBody]] = _UpdateContactChannelError()

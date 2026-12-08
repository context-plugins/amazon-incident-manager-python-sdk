from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GetContactChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GetContactChannelError:
    def map(self, status_code: int, content: bytes) -> GetContactChannelErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_contact_channel_error_mapper: Final[ErrorMapper[GetContactChannelErrorBody]] = _GetContactChannelError()

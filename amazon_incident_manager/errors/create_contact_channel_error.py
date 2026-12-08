from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

CreateContactChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _CreateContactChannelError:
    def map(self, status_code: int, content: bytes) -> CreateContactChannelErrorBody:
        match status_code:
            case 400 | 403 | 409 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


create_contact_channel_error_mapper: Final[ErrorMapper[CreateContactChannelErrorBody]] = _CreateContactChannelError()

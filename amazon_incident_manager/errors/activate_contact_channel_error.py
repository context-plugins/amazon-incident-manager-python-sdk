from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ActivateContactChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ActivateContactChannelError:
    def map(self, status_code: int, content: bytes) -> ActivateContactChannelErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


activate_contact_channel_error_mapper: Final[
    ErrorMapper[ActivateContactChannelErrorBody]
] = _ActivateContactChannelError()

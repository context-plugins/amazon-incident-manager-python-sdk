from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DeactivateContactChannelErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DeactivateContactChannelError:
    def map(self, status_code: int, content: bytes) -> DeactivateContactChannelErrorBody:
        match status_code:
            case 400 | 403 | 404 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


deactivate_contact_channel_error_mapper: Final[
    ErrorMapper[DeactivateContactChannelErrorBody]
] = _DeactivateContactChannelError()

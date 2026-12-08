from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListContactsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListContactsError:
    def map(self, status_code: int, content: bytes) -> ListContactsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_contacts_error_mapper: Final[ErrorMapper[ListContactsErrorBody]] = _ListContactsError()

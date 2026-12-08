from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ListPreviewRotationShiftsErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ListPreviewRotationShiftsError:
    def map(self, status_code: int, content: bytes) -> ListPreviewRotationShiftsErrorBody:
        match status_code:
            case 400 | 403 | 429 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


list_preview_rotation_shifts_error_mapper: Final[
    ErrorMapper[ListPreviewRotationShiftsErrorBody]
] = _ListPreviewRotationShiftsError()

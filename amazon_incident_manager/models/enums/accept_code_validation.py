from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AcceptCodeValidation(str, Enum):
    """An optional field that Incident Manager uses to ENFORCE AcceptCode validation when acknowledging an page.
    Acknowledgement can occur by replying to a page, or when entering the AcceptCode in the console. Enforcing
    AcceptCode validation causes Incident Manager to verify that the code entered by the user matches the code sent by
    Incident Manager with the page. Incident Manager can also IGNORE AcceptCode validation. Ignoring AcceptCode
    validation causes Incident Manager to accept any value entered for the AcceptCode."""

    IGNORE = "IGNORE"
    ENFORCE = "ENFORCE"

    __str__ = str.__str__


AcceptCodeValidationOrStr: TypeAlias = Annotated[AcceptCodeValidation | str, open_enum_validator(AcceptCodeValidation)]

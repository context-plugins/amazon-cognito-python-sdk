from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FeedbackValue(str, Enum):
    """Your feedback to the authentication event. When you provide a FeedbackValue value of valid, you tell Amazon
    Cognito that you trust a user session where Amazon Cognito has evaluated some level of risk. When you provide a
    FeedbackValue value of invalid, you tell Amazon Cognito that you don't trust a user session, or you don't believe
    that Amazon Cognito evaluated a high-enough risk level."""

    VALID = "Valid"
    INVALID = "Invalid"

    __str__ = str.__str__


FeedbackValueOrStr: TypeAlias = Annotated[FeedbackValue | str, open_enum_validator(FeedbackValue)]

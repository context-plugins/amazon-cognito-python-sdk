from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVerifySoftwareTokenResponse(str, Enum):
    """Amazon Cognito can accept or reject the code that you provide. This response parameter indicates the success of
    TOTP verification. Some reasons that this operation might return an error are clock skew on the user's device and
    excessive retries."""

    SUCCESS = "SUCCESS"
    ERROR = "ERROR"

    __str__ = str.__str__


StatusVerifySoftwareTokenResponseOrStr: TypeAlias = Annotated[
    StatusVerifySoftwareTokenResponse | str, open_enum_validator(StatusVerifySoftwareTokenResponse)
]

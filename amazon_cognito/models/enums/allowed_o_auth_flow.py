from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllowedOAuthFlow(str, Enum):
    CODE = "code"
    IMPLICIT = "implicit"
    CLIENT_CREDENTIALS = "client_credentials"

    __str__ = str.__str__


AllowedOAuthFlowOrStr: TypeAlias = Annotated[AllowedOAuthFlow | str, open_enum_validator(AllowedOAuthFlow)]

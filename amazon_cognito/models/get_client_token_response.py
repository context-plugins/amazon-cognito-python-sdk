from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_authentication_result_type import ClientAuthenticationResultType, ClientAuthenticationResultTypeDict


class GetClientTokenResponse(SdkBaseModel):
    client_authentication_result: Optional[ClientAuthenticationResultType] = Field(
        default=UNSET, alias="ClientAuthenticationResult"
    )


class GetClientTokenResponseDict(TypedDict):
    client_authentication_result: NotRequired[ClientAuthenticationResultTypeDict]

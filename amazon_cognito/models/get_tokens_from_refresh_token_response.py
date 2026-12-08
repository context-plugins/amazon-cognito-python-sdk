from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_result_type import AuthenticationResultType, AuthenticationResultTypeDict


class GetTokensFromRefreshTokenResponse(SdkBaseModel):
    authentication_result: Optional[AuthenticationResultType] = Field(default=UNSET, alias="AuthenticationResult")


class GetTokensFromRefreshTokenResponseDict(TypedDict):
    authentication_result: NotRequired[AuthenticationResultTypeDict]

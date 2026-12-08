from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUserPoolMfaConfigRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to query WebAuthn and MFA configuration."""


class GetUserPoolMfaConfigRequestDict(TypedDict):
    user_pool_id: str

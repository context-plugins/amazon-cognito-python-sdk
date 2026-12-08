from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetSigningCertificateRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to view the signing certificate."""


class GetSigningCertificateRequestDict(TypedDict):
    user_pool_id: str

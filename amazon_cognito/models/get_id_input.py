from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetIdInput(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """A standard Amazon Web Services account ID (9+ digits)."""

    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    logins: Optional[dict[str, str]] = Field(default=UNSET, alias="Logins")
    """A set of optional name-value pairs that map provider names to provider tokens. The available provider names for
    Logins are as follows: Facebook: graph.facebook.com Amazon Cognito user pool: cognito-idp..amazonaws.com/, for
    example, cognito-idp.us-east-1.amazonaws.com/us-east-1_123456789. Google: accounts.google.com Amazon: www.amazon.com
    Twitter: api.twitter.com Digits: www.digits.com"""


class GetIdInputDict(TypedDict):
    account_id: NotRequired[str]
    identity_pool_id: str
    logins: NotRequired[dict[str, str]]

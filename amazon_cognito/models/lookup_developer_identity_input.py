from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LookupDeveloperIdentityInput(SdkBaseModel):
    identity_pool_id: str = Field(alias="IdentityPoolId")
    """An identity pool ID in the format REGION:GUID."""

    identity_id: Optional[str] = Field(default=UNSET, alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    developer_user_identifier: Optional[str] = Field(default=UNSET, alias="DeveloperUserIdentifier")
    """A unique ID used by your backend authentication process to identify a user. Typically, a developer identity
    provider would issue many developer user identifiers, in keeping with the number of users."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of identities to return."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """A pagination token. The first call you make will have NextToken set to null. After that the service will return
    NextToken values as needed. For example, let's say you make a request with MaxResults set to 10, and there are 20
    matches in the database. The service will return a pagination token as a part of the response. This token can be
    used to call the API again and get results starting from the 11th match."""


class LookupDeveloperIdentityInputDict(TypedDict):
    identity_pool_id: str
    identity_id: NotRequired[str]
    developer_user_identifier: NotRequired[str]
    max_results: NotRequired[int]
    next_token: NotRequired[str]

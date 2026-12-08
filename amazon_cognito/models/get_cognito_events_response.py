from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCognitoEventsResponse(SdkBaseModel):
    events: Optional[dict[str, str]] = Field(default=UNSET, alias="Events")
    """The Cognito Events returned from the GetCognitoEvents request"""


class GetCognitoEventsResponseDict(TypedDict):
    events: NotRequired[dict[str, str]]

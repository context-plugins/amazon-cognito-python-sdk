from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UserPoolTokenSessionConfigType(SdkBaseModel):
    max_per_user: int = Field(alias="MaxPerUser")
    """The maximum number of active token sessions that a user can have across the user pool. The minimum value is 1 and
    the maximum value is 100. The default is 20. When a user reaches this limit, the next successful authentication
    automatically evicts that user's least recently used token session before it creates the new session. Lowering this
    value doesn't evict existing sessions on its own; the user is brought back within the limit on their next
    sign-in."""


class UserPoolTokenSessionConfigTypeDict(TypedDict):
    max_per_user: int

from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ClientSsoSessionConfigType(SdkBaseModel):
    max_validity_minutes: int = Field(alias="MaxValidityMinutes")
    """The maximum amount of time, in minutes, that this app client silently reuses an existing SSO session, returning a
    new set of tokens without requiring the user to re-authenticate, measured from the user's last fresh authentication.
    The minimum value is 0 and the maximum value is 129600 (90 days). The default is 60. A value of 0 means that this
    app client never silently reuses the SSO session and always re-authenticates the user. The SSO session record and
    its cookie are still created regardless of this value, and other app clients in the same user pool can still reuse
    the session."""


class ClientSsoSessionConfigTypeDict(TypedDict):
    max_validity_minutes: int

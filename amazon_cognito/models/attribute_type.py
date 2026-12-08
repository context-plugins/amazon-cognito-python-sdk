from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttributeType(SdkBaseModel):
    name: str = Field(alias="Name")
    r"""The name of the attribute, for example email or custom:department. In some older user pools, the regex pattern
    for acceptable values of this parameter is [\p{L}\p{M}\p{S}\p{N}\p{P}]+. Older pools will eventually be updated to
    use the new pattern. Affected user pools are those created before May 2024 in US East (N. Virginia), US East (Ohio),
    US West (N. California), US West (Oregon), Asia Pacific (Mumbai), Asia Pacific (Tokyo), Asia Pacific (Seoul), Asia
    Pacific (Singapore), Asia Pacific (Sydney), Canada (Central), Europe (Frankfurt), Europe (Ireland), Europe (London),
    Europe (Paris), Europe (S"""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The value of the attribute."""


class AttributeTypeDict(TypedDict):
    name: str
    value: NotRequired[str]

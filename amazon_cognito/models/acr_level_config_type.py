from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AcrLevelConfigType(SdkBaseModel):
    acr_value: str = Field(alias="AcrValue")
    """The custom name for this authentication context class reference (ACR) level. This value is the URI that Amazon
    Cognito reports in the acr token claim when a user meets this level. The name must be unique across all levels in
    the user pool, including default names."""


class AcrLevelConfigTypeDict(TypedDict):
    acr_value: str

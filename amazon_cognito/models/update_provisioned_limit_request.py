from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .limit_definition_type import LimitDefinitionType, LimitDefinitionTypeDict


class UpdateProvisionedLimitRequest(SdkBaseModel):
    limit_definition: LimitDefinitionType = Field(alias="LimitDefinition")
    requested_limit_value: int = Field(alias="RequestedLimitValue")
    """The provisioned rate to set, in requests per second (RPS)."""


class UpdateProvisionedLimitRequestDict(TypedDict):
    limit_definition: LimitDefinitionTypeDict
    requested_limit_value: int

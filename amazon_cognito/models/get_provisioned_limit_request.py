from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .limit_definition_type import LimitDefinitionType, LimitDefinitionTypeDict


class GetProvisionedLimitRequest(SdkBaseModel):
    limit_definition: LimitDefinitionType = Field(alias="LimitDefinition")


class GetProvisionedLimitRequestDict(TypedDict):
    limit_definition: LimitDefinitionTypeDict

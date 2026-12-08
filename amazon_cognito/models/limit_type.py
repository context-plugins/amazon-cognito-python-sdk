from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .limit_definition_type import LimitDefinitionType, LimitDefinitionTypeDict


class LimitType(SdkBaseModel):
    limit_definition: LimitDefinitionType = Field(alias="LimitDefinition")
    provisioned_limit_value: int = Field(alias="ProvisionedLimitValue")
    """The provisioned limit value, in requests per second (RPS). This is the rate that Amazon Cognito currently
    enforces for your account."""

    free_limit_value: int = Field(alias="FreeLimitValue")
    """The default (free) limit value, in requests per second (RPS). This is the rate included at no additional cost."""


class LimitTypeDict(TypedDict):
    limit_definition: LimitDefinitionTypeDict
    provisioned_limit_value: int
    free_limit_value: int

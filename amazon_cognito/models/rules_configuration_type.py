from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .mapping_rule import MappingRule, MappingRuleDict


class RulesConfigurationType(SdkBaseModel):
    rules: list[MappingRule] = Field(alias="Rules")
    """An array of rules. You can specify up to 25 rules per identity provider. Rules are evaluated in order. The first
    one to match specifies the role."""


class RulesConfigurationTypeDict(TypedDict):
    rules: list[MappingRuleDict]

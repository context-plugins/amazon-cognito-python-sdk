from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.match_type import MatchTypeOrStr


class MappingRule(SdkBaseModel):
    claim: str = Field(alias="Claim")
    """The claim name that must be present in the token, for example, "isAdmin" or "paid"."""

    match_type: MatchTypeOrStr = Field(alias="MatchType")
    """The match condition that specifies how closely the claim value in the IdP token must match Value."""

    value: str = Field(alias="Value")
    """A brief string that the claim must match, for example, "paid" or "yes"."""

    role_arn: str = Field(alias="RoleARN")
    """The role ARN."""


class MappingRuleDict(TypedDict):
    claim: str
    match_type: MatchTypeOrStr
    value: str
    role_arn: str

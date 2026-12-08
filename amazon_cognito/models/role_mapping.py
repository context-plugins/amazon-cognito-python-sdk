from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ambiguous_role_resolution import AmbiguousRoleResolutionOrStr
from .enums.type import TypeOrStr
from .rules_configuration_type import RulesConfigurationType, RulesConfigurationTypeDict


class RoleMapping(SdkBaseModel):
    type_: TypeOrStr = Field(alias="Type")
    """The role mapping type. Token will use cognito:roles and cognito:preferred_role claims from the Cognito identity
    provider token to map groups to roles. Rules will attempt to match claims from the token to map to a role."""

    ambiguous_role_resolution: Optional[AmbiguousRoleResolutionOrStr] = Field(
        default=UNSET, alias="AmbiguousRoleResolution"
    )
    """If you specify Token or Rules as the Type, AmbiguousRoleResolution is required. Specifies the action to be taken
    if either no rules match the claim value for the Rules type, or there is no cognito:preferred_role claim and there
    are multiple cognito:roles matches for the Token type."""

    rules_configuration: Optional[RulesConfigurationType] = Field(default=UNSET, alias="RulesConfiguration")


class RoleMappingDict(TypedDict):
    type_: TypeOrStr
    ambiguous_role_resolution: NotRequired[AmbiguousRoleResolutionOrStr]
    rules_configuration: NotRequired[RulesConfigurationTypeDict]

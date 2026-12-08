from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_user_pool_description_type import StatusUserPoolDescriptionTypeOrStr
from .lambda_config_type import LambdaConfigType, LambdaConfigTypeDict


class UserPoolDescriptionType(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The user pool ID."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The user pool name."""

    lambda_config: Optional[LambdaConfigType] = Field(default=UNSET, alias="LambdaConfig")
    status: Optional[StatusUserPoolDescriptionTypeOrStr] = Field(default=UNSET, alias="Status")
    """The user pool status."""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    replica_regions: Optional[list[str]] = Field(default=UNSET, alias="ReplicaRegions")
    """A list of Amazon Web Services Regions where replicas of this user pool exist."""


class UserPoolDescriptionTypeDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    lambda_config: NotRequired[LambdaConfigTypeDict]
    status: NotRequired[StatusUserPoolDescriptionTypeOrStr]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]
    replica_regions: NotRequired[list[str]]

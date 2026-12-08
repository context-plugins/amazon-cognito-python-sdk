from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GroupType(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the group."""

    user_pool_id: Optional[str] = Field(default=UNSET, alias="UserPoolId")
    """The ID of the user pool that contains the group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A friendly description of the group."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the IAM role associated with the group. If a group has the highest priority of a user's groups, users
    who authenticate with an identity pool get credentials for the RoleArn that's associated with the group."""

    precedence: Optional[int] = Field(default=UNSET, alias="Precedence")
    """A non-negative integer value that specifies the precedence of this group relative to the other groups that a user
    can belong to in the user pool. Zero is the highest precedence value. Groups with lower Precedence values take
    precedence over groups with higher ornull Precedence values. If a user belongs to two or more groups, it is the
    group with the lowest precedence value whose role ARN is given in the user's tokens for the cognito:roles and
    cognito:preferred_role claims. Two groups can have the same Precedence value. If this happens, neither group takes
    precedence over the other. If two grou"""

    last_modified_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastModifiedDate")
    """The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""

    creation_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationDate")
    """The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format.
    Your SDK might render the output in a human-readable format like ISO 8601 or a Java Date object."""


class GroupTypeDict(TypedDict):
    group_name: NotRequired[str]
    user_pool_id: NotRequired[str]
    description: NotRequired[str]
    role_arn: NotRequired[str]
    precedence: NotRequired[int]
    last_modified_date: NotRequired[RFC3339DateTime]
    creation_date: NotRequired[RFC3339DateTime]

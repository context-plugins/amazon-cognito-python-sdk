from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeManagedLoginBrandingRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the managed login branding style that you want to get information about."""

    managed_login_branding_id: str = Field(alias="ManagedLoginBrandingId")
    """The ID of the managed login branding style that you want to get more information about."""

    return_merged_resources: Optional[bool] = Field(default=UNSET, alias="ReturnMergedResources")
    """When true, returns values for branding options that are unchanged from Amazon Cognito defaults. When false or
    when you omit this parameter, returns only values that you customized in your branding style."""


class DescribeManagedLoginBrandingRequestDict(TypedDict):
    user_pool_id: str
    managed_login_branding_id: str
    return_merged_resources: NotRequired[bool]

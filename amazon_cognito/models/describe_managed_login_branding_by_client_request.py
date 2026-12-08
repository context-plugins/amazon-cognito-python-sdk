from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeManagedLoginBrandingByClientRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that contains the app client where you want more information about the managed login
    branding style."""

    client_id: str = Field(alias="ClientId")
    """The app client that's assigned to the branding style that you want more information about."""

    return_merged_resources: Optional[bool] = Field(default=UNSET, alias="ReturnMergedResources")
    """When true, returns values for branding options that are unchanged from Amazon Cognito defaults. When false or
    when you omit this parameter, returns only values that you customized in your branding style."""


class DescribeManagedLoginBrandingByClientRequestDict(TypedDict):
    user_pool_id: str
    client_id: str
    return_merged_resources: NotRequired[bool]

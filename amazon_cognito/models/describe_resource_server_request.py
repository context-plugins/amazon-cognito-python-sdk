from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeResourceServerRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool that hosts the resource server."""

    identifier: str = Field(alias="Identifier")
    """A unique resource server identifier for the resource server. The identifier can be an API friendly name like
    solar-system-data. You can also set an API URL like https://solar-system-data-api.example.com as your identifier.
    Amazon Cognito represents scopes in the access token in the format $resource-server-identifier/$scope. Longer
    scope-identifier strings increase the size of your access tokens."""


class DescribeResourceServerRequestDict(TypedDict):
    user_pool_id: str
    identifier: str

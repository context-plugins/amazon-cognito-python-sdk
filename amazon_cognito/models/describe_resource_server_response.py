from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_server_type import ResourceServerType, ResourceServerTypeDict


class DescribeResourceServerResponse(SdkBaseModel):
    resource_server: ResourceServerType = Field(alias="ResourceServer")


class DescribeResourceServerResponseDict(TypedDict):
    resource_server: ResourceServerTypeDict

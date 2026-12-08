from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_server_type import ResourceServerType, ResourceServerTypeDict


class CreateResourceServerResponse(SdkBaseModel):
    resource_server: ResourceServerType = Field(alias="ResourceServer")


class CreateResourceServerResponseDict(TypedDict):
    resource_server: ResourceServerTypeDict

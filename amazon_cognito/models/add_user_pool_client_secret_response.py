from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_secret_descriptor_type import ClientSecretDescriptorType, ClientSecretDescriptorTypeDict


class AddUserPoolClientSecretResponse(SdkBaseModel):
    client_secret_descriptor: Optional[ClientSecretDescriptorType] = Field(
        default=UNSET, alias="ClientSecretDescriptor"
    )


class AddUserPoolClientSecretResponseDict(TypedDict):
    client_secret_descriptor: NotRequired[ClientSecretDescriptorTypeDict]

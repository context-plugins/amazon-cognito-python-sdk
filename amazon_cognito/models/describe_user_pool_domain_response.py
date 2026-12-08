from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .domain_description_type import DomainDescriptionType, DomainDescriptionTypeDict


class DescribeUserPoolDomainResponse(SdkBaseModel):
    domain_description: Optional[DomainDescriptionType] = Field(default=UNSET, alias="DomainDescription")


class DescribeUserPoolDomainResponseDict(TypedDict):
    domain_description: NotRequired[DomainDescriptionTypeDict]

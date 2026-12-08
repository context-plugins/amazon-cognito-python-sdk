from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeUserPoolDomainRequest(SdkBaseModel):
    domain: str = Field(alias="Domain")
    """The domain that you want to describe. For custom domains, this is the fully-qualified domain name, such as
    auth.example.com. For Amazon Cognito prefix domains, this is the prefix alone, such as auth."""


class DescribeUserPoolDomainRequestDict(TypedDict):
    domain: str

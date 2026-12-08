from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .terms_type import TermsType, TermsTypeDict


class DescribeTermsByClientResponse(SdkBaseModel):
    terms: Optional[TermsType] = Field(default=UNSET, alias="Terms")


class DescribeTermsByClientResponseDict(TypedDict):
    terms: NotRequired[TermsTypeDict]

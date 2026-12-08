from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .terms_type import TermsType, TermsTypeDict


class DescribeTermsResponse(SdkBaseModel):
    terms: Optional[TermsType] = Field(default=UNSET, alias="Terms")


class DescribeTermsResponseDict(TypedDict):
    terms: NotRequired[TermsTypeDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetSigningCertificateResponse(SdkBaseModel):
    certificate: Optional[str] = Field(default=UNSET, alias="Certificate")
    """The x.509 certificate that signs SAML 2.0 authentication requests for your user pool."""


class GetSigningCertificateResponseDict(TypedDict):
    certificate: NotRequired[str]

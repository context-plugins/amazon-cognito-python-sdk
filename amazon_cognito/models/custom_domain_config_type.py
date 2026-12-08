from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.security_policy import SecurityPolicyOrStr


class CustomDomainConfigType(SdkBaseModel):
    certificate_arn: str = Field(alias="CertificateArn")
    """The Amazon Resource Name (ARN) of an Certificate Manager SSL certificate. You use this certificate for the
    subdomain of your custom domain."""

    security_policy: Optional[SecurityPolicyOrStr] = Field(default=UNSET, alias="SecurityPolicy")
    """The security policy for the custom domain. Defines the minimum TLS version and cipher suites that Amazon
    CloudFront supports when communicating with clients. For specific guidance, see Supported protocols and ciphers
    between viewers and CloudFront. Valid values are as follows: TLS_V1_3_2025 (strictest): A post-quantum-ready policy
    requiring TLS 1.3. It provides the strongest security posture and is ideal for workloads where all clients and
    browsers are updated to the latest versions. Supported protocols and ciphers for TLSv1.3_2025. TLS_V1_2_2021
    (recommended): A post-quantum-ready policy whic"""


class CustomDomainConfigTypeDict(TypedDict):
    certificate_arn: str
    security_policy: NotRequired[SecurityPolicyOrStr]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SecurityPolicy(str, Enum):
    """The security policy for the custom domain. Defines the minimum TLS version and cipher suites that Amazon
    CloudFront supports when communicating with clients. For specific guidance, see Supported protocols and ciphers
    between viewers and CloudFront. Valid values are as follows: TLS_V1_3_2025 (strictest): A post-quantum-ready policy
    requiring TLS 1.3. It provides the strongest security posture and is ideal for workloads where all clients and
    browsers are updated to the latest versions. Supported protocols and ciphers for TLSv1.3_2025. TLS_V1_2_2021
    (recommended): A post-quantum-ready policy whic"""

    TLS_V1 = "TLS_V1"
    TLS_V1_2_2021 = "TLS_V1_2_2021"
    TLS_V1_3_2025 = "TLS_V1_3_2025"

    __str__ = str.__str__


SecurityPolicyOrStr: TypeAlias = Annotated[SecurityPolicy | str, open_enum_validator(SecurityPolicy)]

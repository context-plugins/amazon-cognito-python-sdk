from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetCredentialsForIdentityInput(SdkBaseModel):
    identity_id: str = Field(alias="IdentityId")
    """A unique identifier in the format REGION:GUID."""

    logins: Optional[dict[str, str]] = Field(default=UNSET, alias="Logins")
    """A set of optional name-value pairs that map provider names to provider tokens. The name-value pair will follow
    the syntax "provider_name": "provider_user_identifier". Logins should not be specified when trying to get
    credentials for an unauthenticated identity. The Logins parameter is required when using identities associated with
    external identity providers such as Facebook. For examples of Logins maps, see the code examples in the External
    Identity Providers section of the Amazon Cognito Developer Guide."""

    custom_role_arn: Optional[str] = Field(default=UNSET, alias="CustomRoleArn")
    """The Amazon Resource Name (ARN) of the role to be assumed when multiple roles were received in the token from the
    identity provider. For example, a SAML-based identity provider. This parameter is optional for identity providers
    that do not support role customization."""


class GetCredentialsForIdentityInputDict(TypedDict):
    identity_id: str
    logins: NotRequired[dict[str, str]]
    custom_role_arn: NotRequired[str]

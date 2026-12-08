from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_type import KeyTypeOrStr


class KeyConfigurationType(SdkBaseModel):
    key_type: Optional[KeyTypeOrStr] = Field(default=UNSET, alias="KeyType")
    """The type of encryption key used for the user pool. AWS_OWNED_KEY A key owned by Amazon Web Services in Key
    Management Service. CUSTOMER_MANAGED_KEY A key managed by the customer in Key Management Service. You must use a
    multi-region key to enable multi-region replication for a user pool."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The Amazon Resource Name (ARN) of the KMS key used for encryption. If not specified, Amazon Web Services managed
    keys are used."""


class KeyConfigurationTypeDict(TypedDict):
    key_type: NotRequired[KeyTypeOrStr]
    kms_key_arn: NotRequired[str]

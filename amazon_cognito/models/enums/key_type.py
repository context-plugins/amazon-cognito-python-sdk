from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyType(str, Enum):
    """The type of encryption key used for the user pool. AWS_OWNED_KEY A key owned by Amazon Web Services in Key
    Management Service. CUSTOMER_MANAGED_KEY A key managed by the customer in Key Management Service. You must use a
    multi-region key to enable multi-region replication for a user pool."""

    AWS_OWNED_KEY = "AWS_OWNED_KEY"
    CUSTOMER_MANAGED_KEY = "CUSTOMER_MANAGED_KEY"

    __str__ = str.__str__


KeyTypeOrStr: TypeAlias = Annotated[KeyType | str, open_enum_validator(KeyType)]

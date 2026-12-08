from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonCognitoIdentityProviderUserPoolReplicaApi(str, Enum):
    """The current status of the replica. CREATING The replica is being created. INACTIVE The replica has been created,
    but is not accepting requests for end-users. Administrator configuration operations are supported. ACTIVE The
    replica is available for both end-user and administrator operations. DELETING The replica is being deleted."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusAmazonCognitoIdentityProviderUserPoolReplicaApiOrStr: TypeAlias = Annotated[
    StatusAmazonCognitoIdentityProviderUserPoolReplicaApi | str,
    open_enum_validator(StatusAmazonCognitoIdentityProviderUserPoolReplicaApi),
]

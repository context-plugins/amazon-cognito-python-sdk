from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateUserPoolReplicaRequest(str, Enum):
    """The status to set for the replica. Valid values are ACTIVE and INACTIVE."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusUpdateUserPoolReplicaRequestOrStr: TypeAlias = Annotated[
    StatusUpdateUserPoolReplicaRequest | str, open_enum_validator(StatusUpdateUserPoolReplicaRequest)
]

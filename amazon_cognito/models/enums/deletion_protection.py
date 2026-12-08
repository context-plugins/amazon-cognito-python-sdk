from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeletionProtection(str, Enum):
    """When active, DeletionProtection prevents accidental deletion of your user pool. Before you can delete a user pool
    that you have protected against deletion, you must deactivate this feature. When you try to delete a protected user
    pool in a DeleteUserPool API request, Amazon Cognito returns an InvalidParameterException error. To delete a
    protected user pool, send a new DeleteUserPool request after you deactivate deletion protection in an UpdateUserPool
    API request."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


DeletionProtectionOrStr: TypeAlias = Annotated[DeletionProtection | str, open_enum_validator(DeletionProtection)]

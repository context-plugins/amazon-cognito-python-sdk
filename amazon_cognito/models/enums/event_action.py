from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventAction(str, Enum):
    """The action to take for the attempted account takeover action for the associated risk level. Valid values are as
    follows: BLOCK: Block the request. MFA_IF_CONFIGURED: Present an MFA challenge if possible. MFA is possible if the
    user pool has active MFA methods that the user can set up. For example, if the user pool only supports SMS message
    MFA but the user doesn't have a phone number attribute, MFA setup isn't possible. If MFA setup isn't possible, allow
    the request. MFA_REQUIRED: Present an MFA challenge if possible. Block the request if a user hasn't set up MFA. To
    sign in with required MFA,"""

    BLOCK = "BLOCK"
    MFA_IF_CONFIGURED = "MFA_IF_CONFIGURED"
    MFA_REQUIRED = "MFA_REQUIRED"
    NO_ACTION = "NO_ACTION"

    __str__ = str.__str__


EventActionOrStr: TypeAlias = Annotated[EventAction | str, open_enum_validator(EventAction)]

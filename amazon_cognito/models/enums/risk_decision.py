from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RiskDecision(str, Enum):
    """The action taken by adaptive authentication. If NoRisk, your user pool took no action. If AccountTakeover, your
    user pool applied the adaptive authentication automated response that you configured. If Block, your user pool
    prevented the attempt."""

    NO_RISK = "NoRisk"
    ACCOUNT_TAKEOVER = "AccountTakeover"
    BLOCK = "Block"

    __str__ = str.__str__


RiskDecisionOrStr: TypeAlias = Annotated[RiskDecision | str, open_enum_validator(RiskDecision)]

from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PasswordHashingAlgorithm(str, Enum):
    """The password hashing algorithm used to generate the hashes in the CSV file for this import job. Valid values:
    BCRYPT | SCRYPT | ARGON2ID | PBKDF2_SHA256"""

    BCRYPT = "BCRYPT"
    SCRYPT = "SCRYPT"
    ARGON2_ID = "ARGON2ID"
    PBKDF2_SHA256 = "PBKDF2_SHA256"

    __str__ = str.__str__


PasswordHashingAlgorithmOrStr: TypeAlias = Annotated[
    PasswordHashingAlgorithm | str, open_enum_validator(PasswordHashingAlgorithm)
]

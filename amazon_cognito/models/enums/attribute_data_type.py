from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AttributeDataType(str, Enum):
    """The data format of the values for your attribute. When you choose an AttributeDataType, Amazon Cognito validates
    the input against the data type. A custom attribute value in your user's ID token is always a string, for example
    "custom:isMember" : "true" or "custom:YearsAsMember" : "12"."""

    STRING = "String"
    NUMBER = "Number"
    DATE_TIME = "DateTime"
    BOOLEAN = "Boolean"

    __str__ = str.__str__


AttributeDataTypeOrStr: TypeAlias = Annotated[AttributeDataType | str, open_enum_validator(AttributeDataType)]

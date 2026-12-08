from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.attribute_data_type import AttributeDataTypeOrStr
from .number_attribute_constraints_type import NumberAttributeConstraintsType, NumberAttributeConstraintsTypeDict
from .string_attribute_constraints_type import StringAttributeConstraintsType, StringAttributeConstraintsTypeDict


class SchemaAttributeType(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of your user pool attribute. When you create or update a user pool, adding a schema attribute creates a
    custom or developer-only attribute. When you add an attribute with a Name value of MyAttribute, Amazon Cognito
    creates the custom attribute custom:MyAttribute. When DeveloperOnlyAttribute is true, Amazon Cognito creates your
    attribute as dev:MyAttribute. In an operation that describes a user pool, Amazon Cognito returns this value as value
    for standard attributes, custom:value for custom attributes, and dev:value for developer-only attributes.."""

    attribute_data_type: Optional[AttributeDataTypeOrStr] = Field(default=UNSET, alias="AttributeDataType")
    """The data format of the values for your attribute. When you choose an AttributeDataType, Amazon Cognito validates
    the input against the data type. A custom attribute value in your user's ID token is always a string, for example
    "custom:isMember" : "true" or "custom:YearsAsMember" : "12"."""

    developer_only_attribute: Optional[bool] = Field(default=UNSET, alias="DeveloperOnlyAttribute")
    """You should use WriteAttributes in the user pool client to control how attributes can be mutated for new use cases
    instead of using DeveloperOnlyAttribute. Specifies whether the attribute type is developer only. This attribute can
    only be modified by an administrator. Users won't be able to modify this attribute using their access token. For
    example, DeveloperOnlyAttribute can be modified using AdminUpdateUserAttributes but can't be updated using
    UpdateUserAttributes."""

    mutable: Optional[bool] = Field(default=UNSET, alias="Mutable")
    """Specifies whether the value of the attribute can be changed. Any user pool attribute whose value you map from an
    IdP attribute must be mutable, with a parameter value of true. Amazon Cognito updates mapped attributes when users
    sign in to your application through an IdP. If an attribute is immutable, Amazon Cognito throws an error when it
    attempts to update the attribute. For more information, see Specifying Identity Provider Attribute Mappings for Your
    User Pool."""

    required: Optional[bool] = Field(default=UNSET, alias="Required")
    """Specifies whether a user pool attribute is required. If the attribute is required and the user doesn't provide a
    value, registration or sign-in will fail."""

    number_attribute_constraints: Optional[NumberAttributeConstraintsType] = Field(
        default=UNSET, alias="NumberAttributeConstraints"
    )
    string_attribute_constraints: Optional[StringAttributeConstraintsType] = Field(
        default=UNSET, alias="StringAttributeConstraints"
    )


class SchemaAttributeTypeDict(TypedDict):
    name: NotRequired[str]
    attribute_data_type: NotRequired[AttributeDataTypeOrStr]
    developer_only_attribute: NotRequired[bool]
    mutable: NotRequired[bool]
    required: NotRequired[bool]
    number_attribute_constraints: NotRequired[NumberAttributeConstraintsTypeDict]
    string_attribute_constraints: NotRequired[StringAttributeConstraintsTypeDict]

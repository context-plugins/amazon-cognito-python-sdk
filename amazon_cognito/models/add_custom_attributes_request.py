from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .schema_attribute_type import SchemaAttributeType, SchemaAttributeTypeDict


class AddCustomAttributesRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to add custom attributes."""

    custom_attributes: list[SchemaAttributeType] = Field(alias="CustomAttributes")
    """An array of custom attribute names and other properties. Sets the following characteristics: AttributeDataType
    The expected data type. Can be a string, a number, a date and time, or a boolean. Mutable If true, you can grant app
    clients write access to the attribute value. If false, the attribute value can only be set up on sign-up or
    administrator creation of users. Name The attribute name. For an attribute like custom:myAttribute, enter
    myAttribute for this field. Required When true, users who sign up or are created must set a value for the attribute.
    NumberAttributeConstraints The minimum an"""


class AddCustomAttributesRequestDict(TypedDict):
    user_pool_id: str
    custom_attributes: list[SchemaAttributeTypeDict]

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListUsersRequest(SdkBaseModel):
    user_pool_id: str = Field(alias="UserPoolId")
    """The ID of the user pool where you want to display or search for users."""

    attributes_to_get: Optional[list[str]] = Field(default=UNSET, alias="AttributesToGet")
    """A JSON array of user attribute names, for example given_name, that you want Amazon Cognito to include in the
    response for each user. When you don't provide an AttributesToGet parameter, Amazon Cognito returns all attributes
    for each user. Use AttributesToGet with required attributes in your user pool, or in conjunction with Filter. Amazon
    Cognito returns an error if not all users in the results have set a value for the attribute you request. Attributes
    that you can't filter on, including custom attributes, must have a value set in every user profile before an
    AttributesToGet parameter returns"""

    limit: Optional[int] = Field(default=UNSET, alias="Limit")
    """The maximum number of users that you want Amazon Cognito to return in the response. In some SDK contexts, this
    operation might return fewer items than you specify in the Limit parameter without having reached the end of the
    full list. If the response contains a PaginationToken, then there are more results."""

    pagination_token: Optional[str] = Field(default=UNSET, alias="PaginationToken")
    """This API operation returns a limited number of results. The pagination token is an identifier that you can
    present in an additional API request with the same parameters. When you include the pagination token, Amazon Cognito
    returns the next set of items after the current list. Subsequent requests return a new pagination token. By use of
    this token, you can paginate through the full list of items."""

    filter: Optional[str] = Field(default=UNSET, alias="Filter")
    r"""A filter string of the form "AttributeName Filter-Type "AttributeValue". Quotation marks within the filter
    string must be escaped using the backslash (\) character. For example, "family_name = \"Reddy\"". AttributeName: The
    name of the attribute to search for. You can only search for one attribute at a time. Filter-Type: For an exact
    match, use =, for example, "given_name = \"Jon\"". For a prefix ("starts with") match, use ^=, for example,
    "given_name ^= \"Jon\"". AttributeValue: The attribute value that must be matched for each user. If the filter
    string is empty, ListUsers returns all users"""


class ListUsersRequestDict(TypedDict):
    user_pool_id: str
    attributes_to_get: NotRequired[list[str]]
    limit: NotRequired[int]
    pagination_token: NotRequired[str]
    filter: NotRequired[str]

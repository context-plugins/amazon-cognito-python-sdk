from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceServerScopeType(SdkBaseModel):
    scope_name: str = Field(alias="ScopeName")
    """The name of the scope. Amazon Cognito renders custom scopes in the format resourceServerIdentifier/ScopeName. For
    example, if this parameter is exampleScope in the resource server with the identifier exampleResourceServer, you
    request and receive the scope exampleResourceServer/exampleScope."""

    scope_description: str = Field(alias="ScopeDescription")
    """A friendly description of a custom scope."""


class ResourceServerScopeTypeDict(TypedDict):
    scope_name: str
    scope_description: str

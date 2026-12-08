from __future__ import annotations

from dataclasses import dataclass

from .core import AsyncAuthScheme, AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AuthSchemes:
    sigv4: AuthScheme
    sigv4_cognito_idp: AuthScheme


@dataclass(frozen=True, slots=True, kw_only=True)
class AsyncAuthSchemes:
    sigv4: AsyncAuthScheme
    sigv4_cognito_idp: AsyncAuthScheme

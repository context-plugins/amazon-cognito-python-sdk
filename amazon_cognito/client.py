from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_cognito_identity import AmazonCognitoIdentity
from .apis.amazon_cognito_identity_provider import AmazonCognitoIdentityProvider
from .apis.datasets import Datasets
from .apis.managed_login_branding import ManagedLoginBranding
from .apis.operations import Operations
from .apis.term import Term
from .apis.user_pool_client_secret import UserPoolClientSecret
from .apis.user_pool_replica import UserPoolReplica
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonCognitoClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonCognitoClient(BaseAmazonCognitoClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
        sigv4_cognito_idp: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonCognitoClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_COGNITO_SIGV4", "").strip() or None
        if sigv4_cognito_idp is None:
            sigv4_cognito_idp = os.environ.get("AMAZON_COGNITO_SIGV4_COGNITO_IDP", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4"),
            sigv4_cognito_idp=(
                ApiKeyHeaderScheme("Authorization", sigv4_cognito_idp)
                if sigv4_cognito_idp is not None
                else UnconfiguredAuthScheme("sigv4_cognito_idp")
            ),
        )

    @cached_property
    def amazon_cognito_identity(self) -> AmazonCognitoIdentity:
        return AmazonCognitoIdentity(self._raw_client, self._server, self._auth)

    @cached_property
    def amazon_cognito_identity_provider(self) -> AmazonCognitoIdentityProvider:
        return AmazonCognitoIdentityProvider(self._raw_client, self._server, self._auth)

    @cached_property
    def datasets(self) -> Datasets:
        return Datasets(self._raw_client, self._server, self._auth)

    @cached_property
    def managed_login_branding(self) -> ManagedLoginBranding:
        return ManagedLoginBranding(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def term(self) -> Term:
        return Term(self._raw_client, self._server, self._auth)

    @cached_property
    def user_pool_client_secret(self) -> UserPoolClientSecret:
        return UserPoolClientSecret(self._raw_client, self._server, self._auth)

    @cached_property
    def user_pool_replica(self) -> UserPoolReplica:
        return UserPoolReplica(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonCognitoClient

from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_email_lambda_version_config_type import (
    CustomEmailLambdaVersionConfigType,
    CustomEmailLambdaVersionConfigTypeDict,
)
from .custom_sms_lambda_version_config_type import (
    CustomSmsLambdaVersionConfigType,
    CustomSmsLambdaVersionConfigTypeDict,
)
from .inbound_federation_lambda_type import InboundFederationLambdaType, InboundFederationLambdaTypeDict
from .pre_token_generation_version_config_type import (
    PreTokenGenerationVersionConfigType,
    PreTokenGenerationVersionConfigTypeDict,
)


class LambdaConfigType(SdkBaseModel):
    pre_sign_up: Optional[str] = Field(default=UNSET, alias="PreSignUp")
    """The configuration of a pre sign-up Lambda trigger in a user pool. This trigger evaluates new users and can bypass
    confirmation, link a federated user profile, or block sign-up requests."""

    custom_message: Optional[str] = Field(default=UNSET, alias="CustomMessage")
    """A custom message Lambda trigger. This trigger is an opportunity to customize all SMS and email messages from your
    user pool. When a custom message trigger is active, your user pool routes all messages to a Lambda function that
    returns a runtime-customized message subject and body for your user pool to deliver to a user."""

    post_confirmation: Optional[str] = Field(default=UNSET, alias="PostConfirmation")
    """The configuration of a post confirmation Lambda trigger in a user pool. This trigger can take custom actions
    after a user confirms their user account and their email address or phone number."""

    pre_authentication: Optional[str] = Field(default=UNSET, alias="PreAuthentication")
    """The configuration of a pre authentication trigger in a user pool. This trigger can evaluate and modify user
    sign-in events."""

    post_authentication: Optional[str] = Field(default=UNSET, alias="PostAuthentication")
    """The configuration of a post authentication Lambda trigger in a user pool. This trigger can take custom actions
    after a user signs in."""

    define_auth_challenge: Optional[str] = Field(default=UNSET, alias="DefineAuthChallenge")
    """The configuration of a define auth challenge Lambda trigger, one of three triggers in the sequence of the custom
    authentication challenge triggers."""

    create_auth_challenge: Optional[str] = Field(default=UNSET, alias="CreateAuthChallenge")
    """The configuration of a create auth challenge Lambda trigger, one of three triggers in the sequence of the custom
    authentication challenge triggers."""

    verify_auth_challenge_response: Optional[str] = Field(default=UNSET, alias="VerifyAuthChallengeResponse")
    """The configuration of a verify auth challenge Lambda trigger, one of three triggers in the sequence of the custom
    authentication challenge triggers."""

    pre_token_generation: Optional[str] = Field(default=UNSET, alias="PreTokenGeneration")
    """The legacy configuration of a pre token generation Lambda trigger in a user pool. Set this parameter for legacy
    purposes. If you also set an ARN in PreTokenGenerationConfig, its value must be identical to PreTokenGeneration. For
    new instances of pre token generation triggers, set the LambdaArn of PreTokenGenerationConfig."""

    user_migration: Optional[str] = Field(default=UNSET, alias="UserMigration")
    """The configuration of a migrate user Lambda trigger in a user pool. This trigger can create user profiles when
    users sign in or attempt to reset their password with credentials that don't exist yet."""

    pre_token_generation_config: Optional[PreTokenGenerationVersionConfigType] = Field(
        default=UNSET, alias="PreTokenGenerationConfig"
    )
    custom_sms_sender: Optional[CustomSmsLambdaVersionConfigType] = Field(default=UNSET, alias="CustomSMSSender")
    custom_email_sender: Optional[CustomEmailLambdaVersionConfigType] = Field(default=UNSET, alias="CustomEmailSender")
    kms_key_id: Optional[str] = Field(default=UNSET, alias="KMSKeyID")
    """The ARN of an KMS key. Amazon Cognito uses the key to encrypt codes and temporary passwords sent to custom sender
    Lambda triggers."""

    inbound_federation: Optional[InboundFederationLambdaType] = Field(default=UNSET, alias="InboundFederation")


class LambdaConfigTypeDict(TypedDict):
    pre_sign_up: NotRequired[str]
    custom_message: NotRequired[str]
    post_confirmation: NotRequired[str]
    pre_authentication: NotRequired[str]
    post_authentication: NotRequired[str]
    define_auth_challenge: NotRequired[str]
    create_auth_challenge: NotRequired[str]
    verify_auth_challenge_response: NotRequired[str]
    pre_token_generation: NotRequired[str]
    user_migration: NotRequired[str]
    pre_token_generation_config: NotRequired[PreTokenGenerationVersionConfigTypeDict]
    custom_sms_sender: NotRequired[CustomSmsLambdaVersionConfigTypeDict]
    custom_email_sender: NotRequired[CustomEmailLambdaVersionConfigTypeDict]
    kms_key_id: NotRequired[str]
    inbound_federation: NotRequired[InboundFederationLambdaTypeDict]

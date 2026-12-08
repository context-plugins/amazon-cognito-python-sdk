<!-- Generated file — do not edit; regenerated with the SDK. -->

# AmazonCognitoIdentityProvider — operations

Accessor: `client.amazon_cognito_identity_provider` · Source: `amazon_cognito/apis/amazon_cognito_identity_provider.py` · 103 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.amazon_cognito_identity_provider.add_custom_attributes

- **Route**: `POST /#AddCustomAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def add_custom_attributes(x_amz_target: XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddCustomAttributesErrorBody]`
- **Error**: `AddCustomAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonCognitoIdentityProviderAmazonCognitoIdentityProviderApiOrStr` | `amazon_cognito/models/enums/x_amz_target_amazon_cognito_identity_provider_amazon_cognito_identity_provider_api.py` |
| `AddCustomAttributesErrorBody` | `amazon_cognito/errors/add_custom_attributes_error.py` |

### client.amazon_cognito_identity_provider.admin_add_user_to_group

- **Route**: `POST /#AdminAddUserToGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_add_user_to_group(x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminAddUserToGroupErrorBody]`
- **Error**: `AdminAddUserToGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminAddUserToGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_add_user_to_group.py` |
| `AdminAddUserToGroupErrorBody` | `amazon_cognito/errors/admin_add_user_to_group_error.py` |

### client.amazon_cognito_identity_provider.admin_confirm_sign_up

- **Route**: `POST /#AdminConfirmSignUp`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_confirm_sign_up(x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminConfirmSignUpErrorBody]`
- **Error**: `AdminConfirmSignUpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminConfirmSignUpOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_confirm_sign_up.py` |
| `AdminConfirmSignUpErrorBody` | `amazon_cognito/errors/admin_confirm_sign_up_error.py` |

### client.amazon_cognito_identity_provider.admin_create_user

- **Route**: `POST /#AdminCreateUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_create_user(x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminCreateUserErrorBody]`
- **Error**: `AdminCreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminCreateUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_create_user.py` |
| `AdminCreateUserErrorBody` | `amazon_cognito/errors/admin_create_user_error.py` |

### client.amazon_cognito_identity_provider.admin_delete_user

- **Route**: `POST /#AdminDeleteUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_delete_user(x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDeleteUserErrorBody]`
- **Error**: `AdminDeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDeleteUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_delete_user.py` |
| `AdminDeleteUserErrorBody` | `amazon_cognito/errors/admin_delete_user_error.py` |

### client.amazon_cognito_identity_provider.admin_delete_user_attributes

- **Route**: `POST /#AdminDeleteUserAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_delete_user_attributes(x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDeleteUserAttributesErrorBody]`
- **Error**: `AdminDeleteUserAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDeleteUserAttributesOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_delete_user_attributes.py` |
| `AdminDeleteUserAttributesErrorBody` | `amazon_cognito/errors/admin_delete_user_attributes_error.py` |

### client.amazon_cognito_identity_provider.admin_disable_provider_for_user

- **Route**: `POST /#AdminDisableProviderForUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_disable_provider_for_user(x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDisableProviderForUserErrorBody]`
- **Error**: `AdminDisableProviderForUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDisableProviderForUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_disable_provider_for_user.py` |
| `AdminDisableProviderForUserErrorBody` | `amazon_cognito/errors/admin_disable_provider_for_user_error.py` |

### client.amazon_cognito_identity_provider.admin_disable_user

- **Route**: `POST /#AdminDisableUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_disable_user(x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDisableUserErrorBody]`
- **Error**: `AdminDisableUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDisableUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_disable_user.py` |
| `AdminDisableUserErrorBody` | `amazon_cognito/errors/admin_disable_user_error.py` |

### client.amazon_cognito_identity_provider.admin_enable_user

- **Route**: `POST /#AdminEnableUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_enable_user(x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminEnableUserErrorBody]`
- **Error**: `AdminEnableUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminEnableUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_enable_user.py` |
| `AdminEnableUserErrorBody` | `amazon_cognito/errors/admin_enable_user_error.py` |

### client.amazon_cognito_identity_provider.admin_forget_device

- **Route**: `POST /#AdminForgetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_forget_device(x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminForgetDeviceErrorBody]`
- **Error**: `AdminForgetDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminForgetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_forget_device.py` |
| `AdminForgetDeviceErrorBody` | `amazon_cognito/errors/admin_forget_device_error.py` |

### client.amazon_cognito_identity_provider.admin_get_device

- **Route**: `POST /#AdminGetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_get_device(x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminGetDeviceErrorBody]`
- **Error**: `AdminGetDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminGetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_get_device.py` |
| `AdminGetDeviceErrorBody` | `amazon_cognito/errors/admin_get_device_error.py` |

### client.amazon_cognito_identity_provider.admin_get_user

- **Route**: `POST /#AdminGetUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_get_user(x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminGetUserErrorBody]`
- **Error**: `AdminGetUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminGetUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_get_user.py` |
| `AdminGetUserErrorBody` | `amazon_cognito/errors/admin_get_user_error.py` |

### client.amazon_cognito_identity_provider.admin_initiate_auth

- **Route**: `POST /#AdminInitiateAuth`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_initiate_auth(x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminInitiateAuthErrorBody]`
- **Error**: `AdminInitiateAuthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminInitiateAuthOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_initiate_auth.py` |
| `AdminInitiateAuthErrorBody` | `amazon_cognito/errors/admin_initiate_auth_error.py` |

### client.amazon_cognito_identity_provider.admin_link_provider_for_user

- **Route**: `POST /#AdminLinkProviderForUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_link_provider_for_user(x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminLinkProviderForUserErrorBody]`
- **Error**: `AdminLinkProviderForUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminLinkProviderForUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_link_provider_for_user.py` |
| `AdminLinkProviderForUserErrorBody` | `amazon_cognito/errors/admin_link_provider_for_user_error.py` |

### client.amazon_cognito_identity_provider.admin_list_devices

- **Route**: `POST /#AdminListDevices`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_devices(x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListDevicesErrorBody]`
- **Error**: `AdminListDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListDevicesOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_devices.py` |
| `AdminListDevicesErrorBody` | `amazon_cognito/errors/admin_list_devices_error.py` |

### client.amazon_cognito_identity_provider.admin_list_groups_for_user

- **Route**: `POST /#AdminListGroupsForUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_groups_for_user(x_amz_target: XAmzTargetAdminListGroupsForUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListGroupsForUserErrorBody]`
- **Error**: `AdminListGroupsForUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListGroupsForUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_groups_for_user.py` |
| `AdminListGroupsForUserErrorBody` | `amazon_cognito/errors/admin_list_groups_for_user_error.py` |

### client.amazon_cognito_identity_provider.admin_list_user_auth_events

- **Route**: `POST /#AdminListUserAuthEvents`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_user_auth_events(x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListUserAuthEventsErrorBody]`
- **Error**: `AdminListUserAuthEventsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListUserAuthEventsOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_user_auth_events.py` |
| `AdminListUserAuthEventsErrorBody` | `amazon_cognito/errors/admin_list_user_auth_events_error.py` |

### client.amazon_cognito_identity_provider.admin_remove_user_from_group

- **Route**: `POST /#AdminRemoveUserFromGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_remove_user_from_group(x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminRemoveUserFromGroupErrorBody]`
- **Error**: `AdminRemoveUserFromGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminRemoveUserFromGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_remove_user_from_group.py` |
| `AdminRemoveUserFromGroupErrorBody` | `amazon_cognito/errors/admin_remove_user_from_group_error.py` |

### client.amazon_cognito_identity_provider.admin_reset_user_password

- **Route**: `POST /#AdminResetUserPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_reset_user_password(x_amz_target: XAmzTargetAdminResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminResetUserPasswordErrorBody]`
- **Error**: `AdminResetUserPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminResetUserPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_reset_user_password.py` |
| `AdminResetUserPasswordErrorBody` | `amazon_cognito/errors/admin_reset_user_password_error.py` |

### client.amazon_cognito_identity_provider.admin_respond_to_auth_challenge

- **Route**: `POST /#AdminRespondToAuthChallenge`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_respond_to_auth_challenge(x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminRespondToAuthChallengeErrorBody]`
- **Error**: `AdminRespondToAuthChallengeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminRespondToAuthChallengeOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_respond_to_auth_challenge.py` |
| `AdminRespondToAuthChallengeErrorBody` | `amazon_cognito/errors/admin_respond_to_auth_challenge_error.py` |

### client.amazon_cognito_identity_provider.admin_set_user_mfa_preference

- **Route**: `POST /#AdminSetUserMFAPreference`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_set_user_mfa_preference(x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminSetUserMfaPreferenceErrorBody]`
- **Error**: `AdminSetUserMfaPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminSetUserMfaPreferenceOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_set_user_mfa_preference.py` |
| `AdminSetUserMfaPreferenceErrorBody` | `amazon_cognito/errors/admin_set_user_mfa_preference_error.py` |

### client.amazon_cognito_identity_provider.admin_set_user_password

- **Route**: `POST /#AdminSetUserPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_set_user_password(x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminSetUserPasswordErrorBody]`
- **Error**: `AdminSetUserPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminSetUserPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_set_user_password.py` |
| `AdminSetUserPasswordErrorBody` | `amazon_cognito/errors/admin_set_user_password_error.py` |

### client.amazon_cognito_identity_provider.admin_set_user_settings

- **Route**: `POST /#AdminSetUserSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_set_user_settings(x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminSetUserSettingsErrorBody]`
- **Error**: `AdminSetUserSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminSetUserSettingsOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_set_user_settings.py` |
| `AdminSetUserSettingsErrorBody` | `amazon_cognito/errors/admin_set_user_settings_error.py` |

### client.amazon_cognito_identity_provider.admin_update_auth_event_feedback

- **Route**: `POST /#AdminUpdateAuthEventFeedback`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_update_auth_event_feedback(x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUpdateAuthEventFeedbackErrorBody]`
- **Error**: `AdminUpdateAuthEventFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUpdateAuthEventFeedbackOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_update_auth_event_feedback.py` |
| `AdminUpdateAuthEventFeedbackErrorBody` | `amazon_cognito/errors/admin_update_auth_event_feedback_error.py` |

### client.amazon_cognito_identity_provider.admin_update_device_status

- **Route**: `POST /#AdminUpdateDeviceStatus`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_update_device_status(x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUpdateDeviceStatusErrorBody]`
- **Error**: `AdminUpdateDeviceStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUpdateDeviceStatusOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_update_device_status.py` |
| `AdminUpdateDeviceStatusErrorBody` | `amazon_cognito/errors/admin_update_device_status_error.py` |

### client.amazon_cognito_identity_provider.admin_update_user_attributes

- **Route**: `POST /#AdminUpdateUserAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_update_user_attributes(x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUpdateUserAttributesErrorBody]`
- **Error**: `AdminUpdateUserAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUpdateUserAttributesOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_update_user_attributes.py` |
| `AdminUpdateUserAttributesErrorBody` | `amazon_cognito/errors/admin_update_user_attributes_error.py` |

### client.amazon_cognito_identity_provider.admin_user_global_sign_out

- **Route**: `POST /#AdminUserGlobalSignOut`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_user_global_sign_out(x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUserGlobalSignOutErrorBody]`
- **Error**: `AdminUserGlobalSignOutErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUserGlobalSignOutOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_user_global_sign_out.py` |
| `AdminUserGlobalSignOutErrorBody` | `amazon_cognito/errors/admin_user_global_sign_out_error.py` |

### client.amazon_cognito_identity_provider.associate_software_token

- **Route**: `POST /#AssociateSoftwareToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def associate_software_token(x_amz_target: XAmzTargetAssociateSoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssociateSoftwareTokenErrorBody]`
- **Error**: `AssociateSoftwareTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAssociateSoftwareTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_associate_software_token.py` |
| `AssociateSoftwareTokenErrorBody` | `amazon_cognito/errors/associate_software_token_error.py` |

### client.amazon_cognito_identity_provider.change_password

- **Route**: `POST /#ChangePassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def change_password(x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ChangePasswordErrorBody]`
- **Error**: `ChangePasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetChangePasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_change_password.py` |
| `ChangePasswordErrorBody` | `amazon_cognito/errors/change_password_error.py` |

### client.amazon_cognito_identity_provider.confirm_device

- **Route**: `POST /#ConfirmDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def confirm_device(x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmDeviceErrorBody]`
- **Error**: `ConfirmDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_confirm_device.py` |
| `ConfirmDeviceErrorBody` | `amazon_cognito/errors/confirm_device_error.py` |

### client.amazon_cognito_identity_provider.confirm_forgot_password

- **Route**: `POST /#ConfirmForgotPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def confirm_forgot_password(x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmForgotPasswordErrorBody]`
- **Error**: `ConfirmForgotPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmForgotPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_confirm_forgot_password.py` |
| `ConfirmForgotPasswordErrorBody` | `amazon_cognito/errors/confirm_forgot_password_error.py` |

### client.amazon_cognito_identity_provider.confirm_sign_up

- **Route**: `POST /#ConfirmSignUp`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def confirm_sign_up(x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmSignUpErrorBody]`
- **Error**: `ConfirmSignUpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmSignUpOrStr` | `amazon_cognito/models/enums/x_amz_target_confirm_sign_up.py` |
| `ConfirmSignUpErrorBody` | `amazon_cognito/errors/confirm_sign_up_error.py` |

### client.amazon_cognito_identity_provider.create_group

- **Route**: `POST /#CreateGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_group(x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGroupErrorBody]`
- **Error**: `CreateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_create_group.py` |
| `CreateGroupErrorBody` | `amazon_cognito/errors/create_group_error.py` |

### client.amazon_cognito_identity_provider.create_identity_provider

- **Route**: `POST /#CreateIdentityProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_identity_provider(x_amz_target: XAmzTargetCreateIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateIdentityProviderErrorBody]`
- **Error**: `CreateIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateIdentityProviderOrStr` | `amazon_cognito/models/enums/x_amz_target_create_identity_provider.py` |
| `CreateIdentityProviderErrorBody` | `amazon_cognito/errors/create_identity_provider_error.py` |

### client.amazon_cognito_identity_provider.create_resource_server

- **Route**: `POST /#CreateResourceServer`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_resource_server(x_amz_target: XAmzTargetCreateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateResourceServerErrorBody]`
- **Error**: `CreateResourceServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateResourceServerOrStr` | `amazon_cognito/models/enums/x_amz_target_create_resource_server.py` |
| `CreateResourceServerErrorBody` | `amazon_cognito/errors/create_resource_server_error.py` |

### client.amazon_cognito_identity_provider.create_user_import_job

- **Route**: `POST /#CreateUserImportJob`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_user_import_job(x_amz_target: XAmzTargetCreateUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserImportJobErrorBody]`
- **Error**: `CreateUserImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUserImportJobOrStr` | `amazon_cognito/models/enums/x_amz_target_create_user_import_job.py` |
| `CreateUserImportJobErrorBody` | `amazon_cognito/errors/create_user_import_job_error.py` |

### client.amazon_cognito_identity_provider.create_user_pool

- **Route**: `POST /#CreateUserPool`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_user_pool(x_amz_target: XAmzTargetCreateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserPoolErrorBody]`
- **Error**: `CreateUserPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUserPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_create_user_pool.py` |
| `CreateUserPoolErrorBody` | `amazon_cognito/errors/create_user_pool_error.py` |

### client.amazon_cognito_identity_provider.create_user_pool_client

- **Route**: `POST /#CreateUserPoolClient`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_user_pool_client(x_amz_target: XAmzTargetCreateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserPoolClientErrorBody]`
- **Error**: `CreateUserPoolClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUserPoolClientOrStr` | `amazon_cognito/models/enums/x_amz_target_create_user_pool_client.py` |
| `CreateUserPoolClientErrorBody` | `amazon_cognito/errors/create_user_pool_client_error.py` |

### client.amazon_cognito_identity_provider.create_user_pool_domain

- **Route**: `POST /#CreateUserPoolDomain`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def create_user_pool_domain(x_amz_target: XAmzTargetCreateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserPoolDomainErrorBody]`
- **Error**: `CreateUserPoolDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUserPoolDomainOrStr` | `amazon_cognito/models/enums/x_amz_target_create_user_pool_domain.py` |
| `CreateUserPoolDomainErrorBody` | `amazon_cognito/errors/create_user_pool_domain_error.py` |

### client.amazon_cognito_identity_provider.delete_group

- **Route**: `POST /#DeleteGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_group(x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGroupErrorBody]`
- **Error**: `DeleteGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_group.py` |
| `DeleteGroupErrorBody` | `amazon_cognito/errors/delete_group_error.py` |

### client.amazon_cognito_identity_provider.delete_identity_provider

- **Route**: `POST /#DeleteIdentityProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_identity_provider(x_amz_target: XAmzTargetDeleteIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteIdentityProviderErrorBody]`
- **Error**: `DeleteIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteIdentityProviderOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_identity_provider.py` |
| `DeleteIdentityProviderErrorBody` | `amazon_cognito/errors/delete_identity_provider_error.py` |

### client.amazon_cognito_identity_provider.delete_resource_server

- **Route**: `POST /#DeleteResourceServer`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_resource_server(x_amz_target: XAmzTargetDeleteResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteResourceServerErrorBody]`
- **Error**: `DeleteResourceServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteResourceServerOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_resource_server.py` |
| `DeleteResourceServerErrorBody` | `amazon_cognito/errors/delete_resource_server_error.py` |

### client.amazon_cognito_identity_provider.delete_user

- **Route**: `POST /#DeleteUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user(x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user.py` |
| `DeleteUserErrorBody` | `amazon_cognito/errors/delete_user_error.py` |

### client.amazon_cognito_identity_provider.delete_user_attributes

- **Route**: `POST /#DeleteUserAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user_attributes(x_amz_target: XAmzTargetDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserAttributesErrorBody]`
- **Error**: `DeleteUserAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserAttributesOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user_attributes.py` |
| `DeleteUserAttributesErrorBody` | `amazon_cognito/errors/delete_user_attributes_error.py` |

### client.amazon_cognito_identity_provider.delete_user_pool

- **Route**: `POST /#DeleteUserPool`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user_pool(x_amz_target: XAmzTargetDeleteUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPoolErrorBody]`
- **Error**: `DeleteUserPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user_pool.py` |
| `DeleteUserPoolErrorBody` | `amazon_cognito/errors/delete_user_pool_error.py` |

### client.amazon_cognito_identity_provider.delete_user_pool_client

- **Route**: `POST /#DeleteUserPoolClient`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user_pool_client(x_amz_target: XAmzTargetDeleteUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPoolClientErrorBody]`
- **Error**: `DeleteUserPoolClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserPoolClientOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user_pool_client.py` |
| `DeleteUserPoolClientErrorBody` | `amazon_cognito/errors/delete_user_pool_client_error.py` |

### client.amazon_cognito_identity_provider.delete_user_pool_domain

- **Route**: `POST /#DeleteUserPoolDomain`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_user_pool_domain(x_amz_target: XAmzTargetDeleteUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserPoolDomainErrorBody]`
- **Error**: `DeleteUserPoolDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserPoolDomainOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_user_pool_domain.py` |
| `DeleteUserPoolDomainErrorBody` | `amazon_cognito/errors/delete_user_pool_domain_error.py` |

### client.amazon_cognito_identity_provider.describe_identity_provider

- **Route**: `POST /#DescribeIdentityProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_identity_provider(x_amz_target: XAmzTargetDescribeIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIdentityProviderErrorBody]`
- **Error**: `DescribeIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeIdentityProviderOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_identity_provider.py` |
| `DescribeIdentityProviderErrorBody` | `amazon_cognito/errors/describe_identity_provider_error.py` |

### client.amazon_cognito_identity_provider.describe_resource_server

- **Route**: `POST /#DescribeResourceServer`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_resource_server(x_amz_target: XAmzTargetDescribeResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeResourceServerErrorBody]`
- **Error**: `DescribeResourceServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeResourceServerOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_resource_server.py` |
| `DescribeResourceServerErrorBody` | `amazon_cognito/errors/describe_resource_server_error.py` |

### client.amazon_cognito_identity_provider.describe_risk_configuration

- **Route**: `POST /#DescribeRiskConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_risk_configuration(x_amz_target: XAmzTargetDescribeRiskConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRiskConfigurationErrorBody]`
- **Error**: `DescribeRiskConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRiskConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_risk_configuration.py` |
| `DescribeRiskConfigurationErrorBody` | `amazon_cognito/errors/describe_risk_configuration_error.py` |

### client.amazon_cognito_identity_provider.describe_user_import_job

- **Route**: `POST /#DescribeUserImportJob`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_user_import_job(x_amz_target: XAmzTargetDescribeUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUserImportJobErrorBody]`
- **Error**: `DescribeUserImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeUserImportJobOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_user_import_job.py` |
| `DescribeUserImportJobErrorBody` | `amazon_cognito/errors/describe_user_import_job_error.py` |

### client.amazon_cognito_identity_provider.describe_user_pool

- **Route**: `POST /#DescribeUserPool`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_user_pool(x_amz_target: XAmzTargetDescribeUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUserPoolErrorBody]`
- **Error**: `DescribeUserPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeUserPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_user_pool.py` |
| `DescribeUserPoolErrorBody` | `amazon_cognito/errors/describe_user_pool_error.py` |

### client.amazon_cognito_identity_provider.describe_user_pool_client

- **Route**: `POST /#DescribeUserPoolClient`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_user_pool_client(x_amz_target: XAmzTargetDescribeUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUserPoolClientErrorBody]`
- **Error**: `DescribeUserPoolClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeUserPoolClientOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_user_pool_client.py` |
| `DescribeUserPoolClientErrorBody` | `amazon_cognito/errors/describe_user_pool_client_error.py` |

### client.amazon_cognito_identity_provider.describe_user_pool_domain

- **Route**: `POST /#DescribeUserPoolDomain`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def describe_user_pool_domain(x_amz_target: XAmzTargetDescribeUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUserPoolDomainErrorBody]`
- **Error**: `DescribeUserPoolDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeUserPoolDomainOrStr` | `amazon_cognito/models/enums/x_amz_target_describe_user_pool_domain.py` |
| `DescribeUserPoolDomainErrorBody` | `amazon_cognito/errors/describe_user_pool_domain_error.py` |

### client.amazon_cognito_identity_provider.forget_device

- **Route**: `POST /#ForgetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def forget_device(x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ForgetDeviceErrorBody]`
- **Error**: `ForgetDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetForgetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_forget_device.py` |
| `ForgetDeviceErrorBody` | `amazon_cognito/errors/forget_device_error.py` |

### client.amazon_cognito_identity_provider.forgot_password

- **Route**: `POST /#ForgotPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def forgot_password(x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ForgotPasswordErrorBody]`
- **Error**: `ForgotPasswordErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetForgotPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_forgot_password.py` |
| `ForgotPasswordErrorBody` | `amazon_cognito/errors/forgot_password_error.py` |

### client.amazon_cognito_identity_provider.get_csv_header

- **Route**: `POST /#GetCSVHeader`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_csv_header(x_amz_target: XAmzTargetGetCsvHeaderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetCsvHeaderErrorBody]`
- **Error**: `GetCsvHeaderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetCsvHeaderOrStr` | `amazon_cognito/models/enums/x_amz_target_get_csv_header.py` |
| `GetCsvHeaderErrorBody` | `amazon_cognito/errors/get_csv_header_error.py` |

### client.amazon_cognito_identity_provider.get_device

- **Route**: `POST /#GetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_device(x_amz_target: XAmzTargetGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetDeviceErrorBody]`
- **Error**: `GetDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_get_device.py` |
| `GetDeviceErrorBody` | `amazon_cognito/errors/get_device_error.py` |

### client.amazon_cognito_identity_provider.get_group

- **Route**: `POST /#GetGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_group(x_amz_target: XAmzTargetGetGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGroupErrorBody]`
- **Error**: `GetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_get_group.py` |
| `GetGroupErrorBody` | `amazon_cognito/errors/get_group_error.py` |

### client.amazon_cognito_identity_provider.get_identity_provider_by_identifier

- **Route**: `POST /#GetIdentityProviderByIdentifier`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_identity_provider_by_identifier(x_amz_target: XAmzTargetGetIdentityProviderByIdentifierOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetIdentityProviderByIdentifierErrorBody]`
- **Error**: `GetIdentityProviderByIdentifierErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetIdentityProviderByIdentifierOrStr` | `amazon_cognito/models/enums/x_amz_target_get_identity_provider_by_identifier.py` |
| `GetIdentityProviderByIdentifierErrorBody` | `amazon_cognito/errors/get_identity_provider_by_identifier_error.py` |

### client.amazon_cognito_identity_provider.get_log_delivery_configuration

- **Route**: `POST /#GetLogDeliveryConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_log_delivery_configuration(x_amz_target: XAmzTargetGetLogDeliveryConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLogDeliveryConfigurationErrorBody]`
- **Error**: `GetLogDeliveryConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetLogDeliveryConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_get_log_delivery_configuration.py` |
| `GetLogDeliveryConfigurationErrorBody` | `amazon_cognito/errors/get_log_delivery_configuration_error.py` |

### client.amazon_cognito_identity_provider.get_signing_certificate

- **Route**: `POST /#GetSigningCertificate`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_signing_certificate(x_amz_target: XAmzTargetGetSigningCertificateOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSigningCertificateErrorBody]`
- **Error**: `GetSigningCertificateErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSigningCertificateOrStr` | `amazon_cognito/models/enums/x_amz_target_get_signing_certificate.py` |
| `GetSigningCertificateErrorBody` | `amazon_cognito/errors/get_signing_certificate_error.py` |

### client.amazon_cognito_identity_provider.get_ui_customization

- **Route**: `POST /#GetUICustomization`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_ui_customization(x_amz_target: XAmzTargetGetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUiCustomizationErrorBody]`
- **Error**: `GetUiCustomizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUiCustomizationOrStr` | `amazon_cognito/models/enums/x_amz_target_get_ui_customization.py` |
| `GetUiCustomizationErrorBody` | `amazon_cognito/errors/get_ui_customization_error.py` |

### client.amazon_cognito_identity_provider.get_user

- **Route**: `POST /#GetUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_user(x_amz_target: XAmzTargetGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserErrorBody]`
- **Error**: `GetUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserOrStr` | `amazon_cognito/models/enums/x_amz_target_get_user.py` |
| `GetUserErrorBody` | `amazon_cognito/errors/get_user_error.py` |

### client.amazon_cognito_identity_provider.get_user_attribute_verification_code

- **Route**: `POST /#GetUserAttributeVerificationCode`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_user_attribute_verification_code(x_amz_target: XAmzTargetGetUserAttributeVerificationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserAttributeVerificationCodeErrorBody]`
- **Error**: `GetUserAttributeVerificationCodeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserAttributeVerificationCodeOrStr` | `amazon_cognito/models/enums/x_amz_target_get_user_attribute_verification_code.py` |
| `GetUserAttributeVerificationCodeErrorBody` | `amazon_cognito/errors/get_user_attribute_verification_code_error.py` |

### client.amazon_cognito_identity_provider.get_user_pool_mfa_config

- **Route**: `POST /#GetUserPoolMfaConfig`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_user_pool_mfa_config(x_amz_target: XAmzTargetGetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserPoolMfaConfigErrorBody]`
- **Error**: `GetUserPoolMfaConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserPoolMfaConfigOrStr` | `amazon_cognito/models/enums/x_amz_target_get_user_pool_mfa_config.py` |
| `GetUserPoolMfaConfigErrorBody` | `amazon_cognito/errors/get_user_pool_mfa_config_error.py` |

### client.amazon_cognito_identity_provider.global_sign_out

- **Route**: `POST /#GlobalSignOut`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def global_sign_out(x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GlobalSignOutErrorBody]`
- **Error**: `GlobalSignOutErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGlobalSignOutOrStr` | `amazon_cognito/models/enums/x_amz_target_global_sign_out.py` |
| `GlobalSignOutErrorBody` | `amazon_cognito/errors/global_sign_out_error.py` |

### client.amazon_cognito_identity_provider.initiate_auth

- **Route**: `POST /#InitiateAuth`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def initiate_auth(x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InitiateAuthErrorBody]`
- **Error**: `InitiateAuthErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInitiateAuthOrStr` | `amazon_cognito/models/enums/x_amz_target_initiate_auth.py` |
| `InitiateAuthErrorBody` | `amazon_cognito/errors/initiate_auth_error.py` |

### client.amazon_cognito_identity_provider.list_devices

- **Route**: `POST /#ListDevices`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_devices(x_amz_target: XAmzTargetListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListDevicesErrorBody]`
- **Error**: `ListDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListDevicesOrStr` | `amazon_cognito/models/enums/x_amz_target_list_devices.py` |
| `ListDevicesErrorBody` | `amazon_cognito/errors/list_devices_error.py` |

### client.amazon_cognito_identity_provider.list_groups

- **Route**: `POST /#ListGroups`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_groups(x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupsErrorBody]`
- **Error**: `ListGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGroupsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_groups.py` |
| `ListGroupsErrorBody` | `amazon_cognito/errors/list_groups_error.py` |

### client.amazon_cognito_identity_provider.list_identity_providers

- **Route**: `POST /#ListIdentityProviders`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_identity_providers(x_amz_target: XAmzTargetListIdentityProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIdentityProvidersErrorBody]`
- **Error**: `ListIdentityProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIdentityProvidersOrStr` | `amazon_cognito/models/enums/x_amz_target_list_identity_providers.py` |
| `ListIdentityProvidersErrorBody` | `amazon_cognito/errors/list_identity_providers_error.py` |

### client.amazon_cognito_identity_provider.list_resource_servers

- **Route**: `POST /#ListResourceServers`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_resource_servers(x_amz_target: XAmzTargetListResourceServersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListResourceServersErrorBody]`
- **Error**: `ListResourceServersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListResourceServersOrStr` | `amazon_cognito/models/enums/x_amz_target_list_resource_servers.py` |
| `ListResourceServersErrorBody` | `amazon_cognito/errors/list_resource_servers_error.py` |

### client.amazon_cognito_identity_provider.list_tags_for_resource2

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_tags_for_resource2(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResource2ErrorBody]`
- **Error**: `ListTagsForResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_cognito/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResource2ErrorBody` | `amazon_cognito/errors/list_tags_for_resource2_error.py` |

### client.amazon_cognito_identity_provider.list_user_import_jobs

- **Route**: `POST /#ListUserImportJobs`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_user_import_jobs(x_amz_target: XAmzTargetListUserImportJobsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserImportJobsErrorBody]`
- **Error**: `ListUserImportJobsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUserImportJobsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_user_import_jobs.py` |
| `ListUserImportJobsErrorBody` | `amazon_cognito/errors/list_user_import_jobs_error.py` |

### client.amazon_cognito_identity_provider.list_user_pool_clients

- **Route**: `POST /#ListUserPoolClients`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_user_pool_clients(x_amz_target: XAmzTargetListUserPoolClientsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserPoolClientsErrorBody]`
- **Error**: `ListUserPoolClientsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUserPoolClientsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_user_pool_clients.py` |
| `ListUserPoolClientsErrorBody` | `amazon_cognito/errors/list_user_pool_clients_error.py` |

### client.amazon_cognito_identity_provider.list_user_pools

- **Route**: `POST /#ListUserPools`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_user_pools(x_amz_target: XAmzTargetListUserPoolsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserPoolsErrorBody]`
- **Error**: `ListUserPoolsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUserPoolsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_user_pools.py` |
| `ListUserPoolsErrorBody` | `amazon_cognito/errors/list_user_pools_error.py` |

### client.amazon_cognito_identity_provider.list_users

- **Route**: `POST /#ListUsers`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_users(x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUsersErrorBody]`
- **Error**: `ListUsersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUsersOrStr` | `amazon_cognito/models/enums/x_amz_target_list_users.py` |
| `ListUsersErrorBody` | `amazon_cognito/errors/list_users_error.py` |

### client.amazon_cognito_identity_provider.list_users_in_group

- **Route**: `POST /#ListUsersInGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_users_in_group(x_amz_target: XAmzTargetListUsersInGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUsersInGroupErrorBody]`
- **Error**: `ListUsersInGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUsersInGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_list_users_in_group.py` |
| `ListUsersInGroupErrorBody` | `amazon_cognito/errors/list_users_in_group_error.py` |

### client.amazon_cognito_identity_provider.resend_confirmation_code

- **Route**: `POST /#ResendConfirmationCode`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def resend_confirmation_code(x_amz_target: XAmzTargetResendConfirmationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResendConfirmationCodeErrorBody]`
- **Error**: `ResendConfirmationCodeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResendConfirmationCodeOrStr` | `amazon_cognito/models/enums/x_amz_target_resend_confirmation_code.py` |
| `ResendConfirmationCodeErrorBody` | `amazon_cognito/errors/resend_confirmation_code_error.py` |

### client.amazon_cognito_identity_provider.respond_to_auth_challenge

- **Route**: `POST /#RespondToAuthChallenge`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def respond_to_auth_challenge(x_amz_target: XAmzTargetRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RespondToAuthChallengeErrorBody]`
- **Error**: `RespondToAuthChallengeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRespondToAuthChallengeOrStr` | `amazon_cognito/models/enums/x_amz_target_respond_to_auth_challenge.py` |
| `RespondToAuthChallengeErrorBody` | `amazon_cognito/errors/respond_to_auth_challenge_error.py` |

### client.amazon_cognito_identity_provider.revoke_token

- **Route**: `POST /#RevokeToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def revoke_token(x_amz_target: XAmzTargetRevokeTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RevokeTokenErrorBody]`
- **Error**: `RevokeTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRevokeTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_revoke_token.py` |
| `RevokeTokenErrorBody` | `amazon_cognito/errors/revoke_token_error.py` |

### client.amazon_cognito_identity_provider.set_log_delivery_configuration

- **Route**: `POST /#SetLogDeliveryConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_log_delivery_configuration(x_amz_target: XAmzTargetSetLogDeliveryConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetLogDeliveryConfigurationErrorBody]`
- **Error**: `SetLogDeliveryConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetLogDeliveryConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_set_log_delivery_configuration.py` |
| `SetLogDeliveryConfigurationErrorBody` | `amazon_cognito/errors/set_log_delivery_configuration_error.py` |

### client.amazon_cognito_identity_provider.set_risk_configuration

- **Route**: `POST /#SetRiskConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_risk_configuration(x_amz_target: XAmzTargetSetRiskConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetRiskConfigurationErrorBody]`
- **Error**: `SetRiskConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetRiskConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_set_risk_configuration.py` |
| `SetRiskConfigurationErrorBody` | `amazon_cognito/errors/set_risk_configuration_error.py` |

### client.amazon_cognito_identity_provider.set_ui_customization

- **Route**: `POST /#SetUICustomization`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_ui_customization(x_amz_target: XAmzTargetSetUiCustomizationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUiCustomizationErrorBody]`
- **Error**: `SetUiCustomizationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUiCustomizationOrStr` | `amazon_cognito/models/enums/x_amz_target_set_ui_customization.py` |
| `SetUiCustomizationErrorBody` | `amazon_cognito/errors/set_ui_customization_error.py` |

### client.amazon_cognito_identity_provider.set_user_mfa_preference

- **Route**: `POST /#SetUserMFAPreference`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_user_mfa_preference(x_amz_target: XAmzTargetSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUserMfaPreferenceErrorBody]`
- **Error**: `SetUserMfaPreferenceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUserMfaPreferenceOrStr` | `amazon_cognito/models/enums/x_amz_target_set_user_mfa_preference.py` |
| `SetUserMfaPreferenceErrorBody` | `amazon_cognito/errors/set_user_mfa_preference_error.py` |

### client.amazon_cognito_identity_provider.set_user_pool_mfa_config

- **Route**: `POST /#SetUserPoolMfaConfig`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_user_pool_mfa_config(x_amz_target: XAmzTargetSetUserPoolMfaConfigOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUserPoolMfaConfigErrorBody]`
- **Error**: `SetUserPoolMfaConfigErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUserPoolMfaConfigOrStr` | `amazon_cognito/models/enums/x_amz_target_set_user_pool_mfa_config.py` |
| `SetUserPoolMfaConfigErrorBody` | `amazon_cognito/errors/set_user_pool_mfa_config_error.py` |

### client.amazon_cognito_identity_provider.set_user_settings

- **Route**: `POST /#SetUserSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_user_settings(x_amz_target: XAmzTargetSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUserSettingsErrorBody]`
- **Error**: `SetUserSettingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUserSettingsOrStr` | `amazon_cognito/models/enums/x_amz_target_set_user_settings.py` |
| `SetUserSettingsErrorBody` | `amazon_cognito/errors/set_user_settings_error.py` |

### client.amazon_cognito_identity_provider.sign_up

- **Route**: `POST /#SignUp`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def sign_up(x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SignUpErrorBody]`
- **Error**: `SignUpErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSignUpOrStr` | `amazon_cognito/models/enums/x_amz_target_sign_up.py` |
| `SignUpErrorBody` | `amazon_cognito/errors/sign_up_error.py` |

### client.amazon_cognito_identity_provider.start_user_import_job

- **Route**: `POST /#StartUserImportJob`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_user_import_job(x_amz_target: XAmzTargetStartUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartUserImportJobErrorBody]`
- **Error**: `StartUserImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartUserImportJobOrStr` | `amazon_cognito/models/enums/x_amz_target_start_user_import_job.py` |
| `StartUserImportJobErrorBody` | `amazon_cognito/errors/start_user_import_job_error.py` |

### client.amazon_cognito_identity_provider.stop_user_import_job

- **Route**: `POST /#StopUserImportJob`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def stop_user_import_job(x_amz_target: XAmzTargetStopUserImportJobOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopUserImportJobErrorBody]`
- **Error**: `StopUserImportJobErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopUserImportJobOrStr` | `amazon_cognito/models/enums/x_amz_target_stop_user_import_job.py` |
| `StopUserImportJobErrorBody` | `amazon_cognito/errors/stop_user_import_job_error.py` |

### client.amazon_cognito_identity_provider.tag_resource2

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def tag_resource2(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResource2ErrorBody]`
- **Error**: `TagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_cognito/models/enums/x_amz_target_tag_resource.py` |
| `TagResource2ErrorBody` | `amazon_cognito/errors/tag_resource2_error.py` |

### client.amazon_cognito_identity_provider.untag_resource2

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def untag_resource2(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResource2ErrorBody]`
- **Error**: `UntagResource2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_cognito/models/enums/x_amz_target_untag_resource.py` |
| `UntagResource2ErrorBody` | `amazon_cognito/errors/untag_resource2_error.py` |

### client.amazon_cognito_identity_provider.update_auth_event_feedback

- **Route**: `POST /#UpdateAuthEventFeedback`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_auth_event_feedback(x_amz_target: XAmzTargetUpdateAuthEventFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAuthEventFeedbackErrorBody]`
- **Error**: `UpdateAuthEventFeedbackErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateAuthEventFeedbackOrStr` | `amazon_cognito/models/enums/x_amz_target_update_auth_event_feedback.py` |
| `UpdateAuthEventFeedbackErrorBody` | `amazon_cognito/errors/update_auth_event_feedback_error.py` |

### client.amazon_cognito_identity_provider.update_device_status

- **Route**: `POST /#UpdateDeviceStatus`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_device_status(x_amz_target: XAmzTargetUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateDeviceStatusErrorBody]`
- **Error**: `UpdateDeviceStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateDeviceStatusOrStr` | `amazon_cognito/models/enums/x_amz_target_update_device_status.py` |
| `UpdateDeviceStatusErrorBody` | `amazon_cognito/errors/update_device_status_error.py` |

### client.amazon_cognito_identity_provider.update_group

- **Route**: `POST /#UpdateGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_group(x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGroupErrorBody]`
- **Error**: `UpdateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_update_group.py` |
| `UpdateGroupErrorBody` | `amazon_cognito/errors/update_group_error.py` |

### client.amazon_cognito_identity_provider.update_identity_provider

- **Route**: `POST /#UpdateIdentityProvider`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_identity_provider(x_amz_target: XAmzTargetUpdateIdentityProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateIdentityProviderErrorBody]`
- **Error**: `UpdateIdentityProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateIdentityProviderOrStr` | `amazon_cognito/models/enums/x_amz_target_update_identity_provider.py` |
| `UpdateIdentityProviderErrorBody` | `amazon_cognito/errors/update_identity_provider_error.py` |

### client.amazon_cognito_identity_provider.update_resource_server

- **Route**: `POST /#UpdateResourceServer`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_resource_server(x_amz_target: XAmzTargetUpdateResourceServerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateResourceServerErrorBody]`
- **Error**: `UpdateResourceServerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateResourceServerOrStr` | `amazon_cognito/models/enums/x_amz_target_update_resource_server.py` |
| `UpdateResourceServerErrorBody` | `amazon_cognito/errors/update_resource_server_error.py` |

### client.amazon_cognito_identity_provider.update_user_attributes

- **Route**: `POST /#UpdateUserAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_user_attributes(x_amz_target: XAmzTargetUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserAttributesErrorBody]`
- **Error**: `UpdateUserAttributesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUserAttributesOrStr` | `amazon_cognito/models/enums/x_amz_target_update_user_attributes.py` |
| `UpdateUserAttributesErrorBody` | `amazon_cognito/errors/update_user_attributes_error.py` |

### client.amazon_cognito_identity_provider.update_user_pool

- **Route**: `POST /#UpdateUserPool`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_user_pool(x_amz_target: XAmzTargetUpdateUserPoolOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserPoolErrorBody]`
- **Error**: `UpdateUserPoolErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUserPoolOrStr` | `amazon_cognito/models/enums/x_amz_target_update_user_pool.py` |
| `UpdateUserPoolErrorBody` | `amazon_cognito/errors/update_user_pool_error.py` |

### client.amazon_cognito_identity_provider.update_user_pool_client

- **Route**: `POST /#UpdateUserPoolClient`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_user_pool_client(x_amz_target: XAmzTargetUpdateUserPoolClientOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserPoolClientErrorBody]`
- **Error**: `UpdateUserPoolClientErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUserPoolClientOrStr` | `amazon_cognito/models/enums/x_amz_target_update_user_pool_client.py` |
| `UpdateUserPoolClientErrorBody` | `amazon_cognito/errors/update_user_pool_client_error.py` |

### client.amazon_cognito_identity_provider.update_user_pool_domain

- **Route**: `POST /#UpdateUserPoolDomain`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_user_pool_domain(x_amz_target: XAmzTargetUpdateUserPoolDomainOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserPoolDomainErrorBody]`
- **Error**: `UpdateUserPoolDomainErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUserPoolDomainOrStr` | `amazon_cognito/models/enums/x_amz_target_update_user_pool_domain.py` |
| `UpdateUserPoolDomainErrorBody` | `amazon_cognito/errors/update_user_pool_domain_error.py` |

### client.amazon_cognito_identity_provider.verify_software_token

- **Route**: `POST /#VerifySoftwareToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def verify_software_token(x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifySoftwareTokenErrorBody]`
- **Error**: `VerifySoftwareTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifySoftwareTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_verify_software_token.py` |
| `VerifySoftwareTokenErrorBody` | `amazon_cognito/errors/verify_software_token_error.py` |

### client.amazon_cognito_identity_provider.verify_user_attribute

- **Route**: `POST /#VerifyUserAttribute`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def verify_user_attribute(x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyUserAttributeErrorBody]`
- **Error**: `VerifyUserAttributeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyUserAttributeOrStr` | `amazon_cognito/models/enums/x_amz_target_verify_user_attribute.py` |
| `VerifyUserAttributeErrorBody` | `amazon_cognito/errors/verify_user_attribute_error.py` |


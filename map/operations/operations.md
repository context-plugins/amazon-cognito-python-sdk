<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_cognito/apis/operations.py` · 75 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.admin_add_user_to_group2

- **Route**: `POST /#AdminAddUserToGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_add_user_to_group2(x_amz_target: XAmzTargetAdminAddUserToGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminAddUserToGroup2ErrorBody]`
- **Error**: `AdminAddUserToGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminAddUserToGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_add_user_to_group.py` |
| `AdminAddUserToGroup2ErrorBody` | `amazon_cognito/errors/admin_add_user_to_group2_error.py` |

### client.operations.admin_confirm_sign_up2

- **Route**: `POST /#AdminConfirmSignUp`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_confirm_sign_up2(x_amz_target: XAmzTargetAdminConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminConfirmSignUp2ErrorBody]`
- **Error**: `AdminConfirmSignUp2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminConfirmSignUpOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_confirm_sign_up.py` |
| `AdminConfirmSignUp2ErrorBody` | `amazon_cognito/errors/admin_confirm_sign_up2_error.py` |

### client.operations.admin_create_user2

- **Route**: `POST /#AdminCreateUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_create_user2(x_amz_target: XAmzTargetAdminCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminCreateUser2ErrorBody]`
- **Error**: `AdminCreateUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminCreateUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_create_user.py` |
| `AdminCreateUser2ErrorBody` | `amazon_cognito/errors/admin_create_user2_error.py` |

### client.operations.admin_delete_software_token

- **Route**: `POST /#AdminDeleteSoftwareToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_delete_software_token(x_amz_target: XAmzTargetAdminDeleteSoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDeleteSoftwareTokenErrorBody]`
- **Error**: `AdminDeleteSoftwareTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDeleteSoftwareTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_delete_software_token.py` |
| `AdminDeleteSoftwareTokenErrorBody` | `amazon_cognito/errors/admin_delete_software_token_error.py` |

### client.operations.admin_delete_user2

- **Route**: `POST /#AdminDeleteUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_delete_user2(x_amz_target: XAmzTargetAdminDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDeleteUser2ErrorBody]`
- **Error**: `AdminDeleteUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDeleteUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_delete_user.py` |
| `AdminDeleteUser2ErrorBody` | `amazon_cognito/errors/admin_delete_user2_error.py` |

### client.operations.admin_delete_user_attributes2

- **Route**: `POST /#AdminDeleteUserAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_delete_user_attributes2(x_amz_target: XAmzTargetAdminDeleteUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDeleteUserAttributes2ErrorBody]`
- **Error**: `AdminDeleteUserAttributes2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDeleteUserAttributesOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_delete_user_attributes.py` |
| `AdminDeleteUserAttributes2ErrorBody` | `amazon_cognito/errors/admin_delete_user_attributes2_error.py` |

### client.operations.admin_disable_provider_for_user2

- **Route**: `POST /#AdminDisableProviderForUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_disable_provider_for_user2(x_amz_target: XAmzTargetAdminDisableProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDisableProviderForUser2ErrorBody]`
- **Error**: `AdminDisableProviderForUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDisableProviderForUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_disable_provider_for_user.py` |
| `AdminDisableProviderForUser2ErrorBody` | `amazon_cognito/errors/admin_disable_provider_for_user2_error.py` |

### client.operations.admin_disable_user2

- **Route**: `POST /#AdminDisableUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_disable_user2(x_amz_target: XAmzTargetAdminDisableUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminDisableUser2ErrorBody]`
- **Error**: `AdminDisableUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminDisableUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_disable_user.py` |
| `AdminDisableUser2ErrorBody` | `amazon_cognito/errors/admin_disable_user2_error.py` |

### client.operations.admin_enable_user2

- **Route**: `POST /#AdminEnableUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_enable_user2(x_amz_target: XAmzTargetAdminEnableUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminEnableUser2ErrorBody]`
- **Error**: `AdminEnableUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminEnableUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_enable_user.py` |
| `AdminEnableUser2ErrorBody` | `amazon_cognito/errors/admin_enable_user2_error.py` |

### client.operations.admin_forget_device2

- **Route**: `POST /#AdminForgetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_forget_device2(x_amz_target: XAmzTargetAdminForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminForgetDevice2ErrorBody]`
- **Error**: `AdminForgetDevice2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminForgetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_forget_device.py` |
| `AdminForgetDevice2ErrorBody` | `amazon_cognito/errors/admin_forget_device2_error.py` |

### client.operations.admin_get_device2

- **Route**: `POST /#AdminGetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_get_device2(x_amz_target: XAmzTargetAdminGetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminGetDevice2ErrorBody]`
- **Error**: `AdminGetDevice2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminGetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_get_device.py` |
| `AdminGetDevice2ErrorBody` | `amazon_cognito/errors/admin_get_device2_error.py` |

### client.operations.admin_get_user2

- **Route**: `POST /#AdminGetUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_get_user2(x_amz_target: XAmzTargetAdminGetUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminGetUser2ErrorBody]`
- **Error**: `AdminGetUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminGetUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_get_user.py` |
| `AdminGetUser2ErrorBody` | `amazon_cognito/errors/admin_get_user2_error.py` |

### client.operations.admin_get_user_auth_factors

- **Route**: `POST /#AdminGetUserAuthFactors`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_get_user_auth_factors(x_amz_target: XAmzTargetAdminGetUserAuthFactorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminGetUserAuthFactorsErrorBody]`
- **Error**: `AdminGetUserAuthFactorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminGetUserAuthFactorsOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_get_user_auth_factors.py` |
| `AdminGetUserAuthFactorsErrorBody` | `amazon_cognito/errors/admin_get_user_auth_factors_error.py` |

### client.operations.admin_initiate_auth2

- **Route**: `POST /#AdminInitiateAuth`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_initiate_auth2(x_amz_target: XAmzTargetAdminInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminInitiateAuth2ErrorBody]`
- **Error**: `AdminInitiateAuth2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminInitiateAuthOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_initiate_auth.py` |
| `AdminInitiateAuth2ErrorBody` | `amazon_cognito/errors/admin_initiate_auth2_error.py` |

### client.operations.admin_link_provider_for_user2

- **Route**: `POST /#AdminLinkProviderForUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_link_provider_for_user2(x_amz_target: XAmzTargetAdminLinkProviderForUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminLinkProviderForUser2ErrorBody]`
- **Error**: `AdminLinkProviderForUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminLinkProviderForUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_link_provider_for_user.py` |
| `AdminLinkProviderForUser2ErrorBody` | `amazon_cognito/errors/admin_link_provider_for_user2_error.py` |

### client.operations.admin_list_devices2

- **Route**: `POST /#AdminListDevices`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_devices2(x_amz_target: XAmzTargetAdminListDevicesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListDevices2ErrorBody]`
- **Error**: `AdminListDevices2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListDevicesOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_devices.py` |
| `AdminListDevices2ErrorBody` | `amazon_cognito/errors/admin_list_devices2_error.py` |

### client.operations.admin_list_groups_for_user2

- **Route**: `POST /#AdminListGroupsForUser`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_groups_for_user2(x_amz_target: XAmzTargetAdminListGroupsForUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListGroupsForUser2ErrorBody]`
- **Error**: `AdminListGroupsForUser2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListGroupsForUserOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_groups_for_user.py` |
| `AdminListGroupsForUser2ErrorBody` | `amazon_cognito/errors/admin_list_groups_for_user2_error.py` |

### client.operations.admin_list_user_auth_events2

- **Route**: `POST /#AdminListUserAuthEvents`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_user_auth_events2(x_amz_target: XAmzTargetAdminListUserAuthEventsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListUserAuthEvents2ErrorBody]`
- **Error**: `AdminListUserAuthEvents2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListUserAuthEventsOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_user_auth_events.py` |
| `AdminListUserAuthEvents2ErrorBody` | `amazon_cognito/errors/admin_list_user_auth_events2_error.py` |

### client.operations.admin_list_user_sessions

- **Route**: `POST /#AdminListUserSessions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_list_user_sessions(x_amz_target: XAmzTargetAdminListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminListUserSessionsErrorBody]`
- **Error**: `AdminListUserSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminListUserSessionsOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_list_user_sessions.py` |
| `AdminListUserSessionsErrorBody` | `amazon_cognito/errors/admin_list_user_sessions_error.py` |

### client.operations.admin_remove_user_from_group2

- **Route**: `POST /#AdminRemoveUserFromGroup`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_remove_user_from_group2(x_amz_target: XAmzTargetAdminRemoveUserFromGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminRemoveUserFromGroup2ErrorBody]`
- **Error**: `AdminRemoveUserFromGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminRemoveUserFromGroupOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_remove_user_from_group.py` |
| `AdminRemoveUserFromGroup2ErrorBody` | `amazon_cognito/errors/admin_remove_user_from_group2_error.py` |

### client.operations.admin_reset_user_password2

- **Route**: `POST /#AdminResetUserPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_reset_user_password2(x_amz_target: XAmzTargetAdminResetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminResetUserPassword2ErrorBody]`
- **Error**: `AdminResetUserPassword2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminResetUserPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_reset_user_password.py` |
| `AdminResetUserPassword2ErrorBody` | `amazon_cognito/errors/admin_reset_user_password2_error.py` |

### client.operations.admin_respond_to_auth_challenge2

- **Route**: `POST /#AdminRespondToAuthChallenge`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_respond_to_auth_challenge2(x_amz_target: XAmzTargetAdminRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminRespondToAuthChallenge2ErrorBody]`
- **Error**: `AdminRespondToAuthChallenge2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminRespondToAuthChallengeOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_respond_to_auth_challenge.py` |
| `AdminRespondToAuthChallenge2ErrorBody` | `amazon_cognito/errors/admin_respond_to_auth_challenge2_error.py` |

### client.operations.admin_revoke_user_session

- **Route**: `POST /#AdminRevokeUserSession`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_revoke_user_session(x_amz_target: XAmzTargetAdminRevokeUserSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminRevokeUserSessionErrorBody]`
- **Error**: `AdminRevokeUserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminRevokeUserSessionOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_revoke_user_session.py` |
| `AdminRevokeUserSessionErrorBody` | `amazon_cognito/errors/admin_revoke_user_session_error.py` |

### client.operations.admin_set_user_mfa_preference2

- **Route**: `POST /#AdminSetUserMFAPreference`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_set_user_mfa_preference2(x_amz_target: XAmzTargetAdminSetUserMfaPreferenceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminSetUserMfaPreference2ErrorBody]`
- **Error**: `AdminSetUserMfaPreference2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminSetUserMfaPreferenceOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_set_user_mfa_preference.py` |
| `AdminSetUserMfaPreference2ErrorBody` | `amazon_cognito/errors/admin_set_user_mfa_preference2_error.py` |

### client.operations.admin_set_user_password2

- **Route**: `POST /#AdminSetUserPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_set_user_password2(x_amz_target: XAmzTargetAdminSetUserPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminSetUserPassword2ErrorBody]`
- **Error**: `AdminSetUserPassword2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminSetUserPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_set_user_password.py` |
| `AdminSetUserPassword2ErrorBody` | `amazon_cognito/errors/admin_set_user_password2_error.py` |

### client.operations.admin_set_user_settings2

- **Route**: `POST /#AdminSetUserSettings`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_set_user_settings2(x_amz_target: XAmzTargetAdminSetUserSettingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminSetUserSettings2ErrorBody]`
- **Error**: `AdminSetUserSettings2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminSetUserSettingsOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_set_user_settings.py` |
| `AdminSetUserSettings2ErrorBody` | `amazon_cognito/errors/admin_set_user_settings2_error.py` |

### client.operations.admin_update_auth_event_feedback2

- **Route**: `POST /#AdminUpdateAuthEventFeedback`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_update_auth_event_feedback2(x_amz_target: XAmzTargetAdminUpdateAuthEventFeedbackOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUpdateAuthEventFeedback2ErrorBody]`
- **Error**: `AdminUpdateAuthEventFeedback2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUpdateAuthEventFeedbackOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_update_auth_event_feedback.py` |
| `AdminUpdateAuthEventFeedback2ErrorBody` | `amazon_cognito/errors/admin_update_auth_event_feedback2_error.py` |

### client.operations.admin_update_device_status2

- **Route**: `POST /#AdminUpdateDeviceStatus`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_update_device_status2(x_amz_target: XAmzTargetAdminUpdateDeviceStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUpdateDeviceStatus2ErrorBody]`
- **Error**: `AdminUpdateDeviceStatus2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUpdateDeviceStatusOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_update_device_status.py` |
| `AdminUpdateDeviceStatus2ErrorBody` | `amazon_cognito/errors/admin_update_device_status2_error.py` |

### client.operations.admin_update_user_attributes2

- **Route**: `POST /#AdminUpdateUserAttributes`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_update_user_attributes2(x_amz_target: XAmzTargetAdminUpdateUserAttributesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUpdateUserAttributes2ErrorBody]`
- **Error**: `AdminUpdateUserAttributes2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUpdateUserAttributesOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_update_user_attributes.py` |
| `AdminUpdateUserAttributes2ErrorBody` | `amazon_cognito/errors/admin_update_user_attributes2_error.py` |

### client.operations.admin_user_global_sign_out2

- **Route**: `POST /#AdminUserGlobalSignOut`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def admin_user_global_sign_out2(x_amz_target: XAmzTargetAdminUserGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AdminUserGlobalSignOut2ErrorBody]`
- **Error**: `AdminUserGlobalSignOut2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAdminUserGlobalSignOutOrStr` | `amazon_cognito/models/enums/x_amz_target_admin_user_global_sign_out.py` |
| `AdminUserGlobalSignOut2ErrorBody` | `amazon_cognito/errors/admin_user_global_sign_out2_error.py` |

### client.operations.bulk_publish

- **Route**: `POST /identitypools/{IdentityPoolId}/bulkpublish`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def bulk_publish(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId`
- **Returns (parsed)**: `BulkPublishResponse`
- **Returns (raw)**: `ApiResult[BulkPublishResponse, BulkPublishErrorBody]`
- **Error**: `BulkPublishErrorBody` — **Case A (typed)**
- **Error arms**: `AlreadyStreamedException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `BulkPublishResponse` | `amazon_cognito/models/bulk_publish_response.py` |
| `BulkPublishErrorBody` | `amazon_cognito/errors/bulk_publish_error.py` |
| `AlreadyStreamedException` | `amazon_cognito/models/already_streamed_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.change_password2

- **Route**: `POST /#ChangePassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def change_password2(x_amz_target: XAmzTargetChangePasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ChangePassword2ErrorBody]`
- **Error**: `ChangePassword2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetChangePasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_change_password.py` |
| `ChangePassword2ErrorBody` | `amazon_cognito/errors/change_password2_error.py` |

### client.operations.complete_web_authn_registration

- **Route**: `POST /#CompleteWebAuthnRegistration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def complete_web_authn_registration(x_amz_target: XAmzTargetCompleteWebAuthnRegistrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CompleteWebAuthnRegistrationErrorBody]`
- **Error**: `CompleteWebAuthnRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCompleteWebAuthnRegistrationOrStr` | `amazon_cognito/models/enums/x_amz_target_complete_web_authn_registration.py` |
| `CompleteWebAuthnRegistrationErrorBody` | `amazon_cognito/errors/complete_web_authn_registration_error.py` |

### client.operations.confirm_device2

- **Route**: `POST /#ConfirmDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def confirm_device2(x_amz_target: XAmzTargetConfirmDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmDevice2ErrorBody]`
- **Error**: `ConfirmDevice2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_confirm_device.py` |
| `ConfirmDevice2ErrorBody` | `amazon_cognito/errors/confirm_device2_error.py` |

### client.operations.confirm_forgot_password2

- **Route**: `POST /#ConfirmForgotPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def confirm_forgot_password2(x_amz_target: XAmzTargetConfirmForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmForgotPassword2ErrorBody]`
- **Error**: `ConfirmForgotPassword2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmForgotPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_confirm_forgot_password.py` |
| `ConfirmForgotPassword2ErrorBody` | `amazon_cognito/errors/confirm_forgot_password2_error.py` |

### client.operations.confirm_sign_up2

- **Route**: `POST /#ConfirmSignUp`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def confirm_sign_up2(x_amz_target: XAmzTargetConfirmSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ConfirmSignUp2ErrorBody]`
- **Error**: `ConfirmSignUp2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetConfirmSignUpOrStr` | `amazon_cognito/models/enums/x_amz_target_confirm_sign_up.py` |
| `ConfirmSignUp2ErrorBody` | `amazon_cognito/errors/confirm_sign_up2_error.py` |

### client.operations.delete_web_authn_credential

- **Route**: `POST /#DeleteWebAuthnCredential`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def delete_web_authn_credential(x_amz_target: XAmzTargetDeleteWebAuthnCredentialOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteWebAuthnCredentialErrorBody]`
- **Error**: `DeleteWebAuthnCredentialErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteWebAuthnCredentialOrStr` | `amazon_cognito/models/enums/x_amz_target_delete_web_authn_credential.py` |
| `DeleteWebAuthnCredentialErrorBody` | `amazon_cognito/errors/delete_web_authn_credential_error.py` |

### client.operations.describe_identity_pool_usage

- **Route**: `GET /identitypools/{IdentityPoolId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def describe_identity_pool_usage(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId`
- **Returns (parsed)**: `DescribeIdentityPoolUsageResponse`
- **Returns (raw)**: `ApiResult[DescribeIdentityPoolUsageResponse, DescribeIdentityPoolUsageErrorBody]`
- **Error**: `DescribeIdentityPoolUsageErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeIdentityPoolUsageResponse` | `amazon_cognito/models/describe_identity_pool_usage_response.py` |
| `DescribeIdentityPoolUsageErrorBody` | `amazon_cognito/errors/describe_identity_pool_usage_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.describe_identity_usage

- **Route**: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def describe_identity_usage(identity_pool_id: str, identity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId`
- **Returns (parsed)**: `DescribeIdentityUsageResponse`
- **Returns (raw)**: `ApiResult[DescribeIdentityUsageResponse, DescribeIdentityUsageErrorBody]`
- **Error**: `DescribeIdentityUsageErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeIdentityUsageResponse` | `amazon_cognito/models/describe_identity_usage_response.py` |
| `DescribeIdentityUsageErrorBody` | `amazon_cognito/errors/describe_identity_usage_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.forget_device2

- **Route**: `POST /#ForgetDevice`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def forget_device2(x_amz_target: XAmzTargetForgetDeviceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ForgetDevice2ErrorBody]`
- **Error**: `ForgetDevice2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetForgetDeviceOrStr` | `amazon_cognito/models/enums/x_amz_target_forget_device.py` |
| `ForgetDevice2ErrorBody` | `amazon_cognito/errors/forget_device2_error.py` |

### client.operations.forgot_password2

- **Route**: `POST /#ForgotPassword`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def forgot_password2(x_amz_target: XAmzTargetForgotPasswordOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ForgotPassword2ErrorBody]`
- **Error**: `ForgotPassword2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetForgotPasswordOrStr` | `amazon_cognito/models/enums/x_amz_target_forgot_password.py` |
| `ForgotPassword2ErrorBody` | `amazon_cognito/errors/forgot_password2_error.py` |

### client.operations.get_bulk_publish_details

- **Route**: `POST /identitypools/{IdentityPoolId}/getBulkPublishDetails`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def get_bulk_publish_details(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId`
- **Returns (parsed)**: `GetBulkPublishDetailsResponse`
- **Returns (raw)**: `ApiResult[GetBulkPublishDetailsResponse, GetBulkPublishDetailsErrorBody]`
- **Error**: `GetBulkPublishDetailsErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBulkPublishDetailsResponse` | `amazon_cognito/models/get_bulk_publish_details_response.py` |
| `GetBulkPublishDetailsErrorBody` | `amazon_cognito/errors/get_bulk_publish_details_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.get_client_token

- **Route**: `POST /#GetClientToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_client_token(x_amz_target: XAmzTargetGetClientTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetClientTokenErrorBody]`
- **Error**: `GetClientTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetClientTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_get_client_token.py` |
| `GetClientTokenErrorBody` | `amazon_cognito/errors/get_client_token_error.py` |

### client.operations.get_cognito_events

- **Route**: `GET /identitypools/{IdentityPoolId}/events`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def get_cognito_events(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId`
- **Returns (parsed)**: `GetCognitoEventsResponse`
- **Returns (raw)**: `ApiResult[GetCognitoEventsResponse, GetCognitoEventsErrorBody]`
- **Error**: `GetCognitoEventsErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCognitoEventsResponse` | `amazon_cognito/models/get_cognito_events_response.py` |
| `GetCognitoEventsErrorBody` | `amazon_cognito/errors/get_cognito_events_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.get_identity_pool_configuration

- **Route**: `GET /identitypools/{IdentityPoolId}/configuration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def get_identity_pool_configuration(identity_pool_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId`
- **Returns (parsed)**: `GetIdentityPoolConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetIdentityPoolConfigurationResponse, GetIdentityPoolConfigurationErrorBody]`
- **Error**: `GetIdentityPoolConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetIdentityPoolConfigurationResponse` | `amazon_cognito/models/get_identity_pool_configuration_response.py` |
| `GetIdentityPoolConfigurationErrorBody` | `amazon_cognito/errors/get_identity_pool_configuration_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.get_provisioned_limit

- **Route**: `POST /#GetProvisionedLimit`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_provisioned_limit(x_amz_target: XAmzTargetGetProvisionedLimitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetProvisionedLimitErrorBody]`
- **Error**: `GetProvisionedLimitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetProvisionedLimitOrStr` | `amazon_cognito/models/enums/x_amz_target_get_provisioned_limit.py` |
| `GetProvisionedLimitErrorBody` | `amazon_cognito/errors/get_provisioned_limit_error.py` |

### client.operations.get_tokens_from_refresh_token

- **Route**: `POST /#GetTokensFromRefreshToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_tokens_from_refresh_token(x_amz_target: XAmzTargetGetTokensFromRefreshTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetTokensFromRefreshTokenErrorBody]`
- **Error**: `GetTokensFromRefreshTokenErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetTokensFromRefreshTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_get_tokens_from_refresh_token.py` |
| `GetTokensFromRefreshTokenErrorBody` | `amazon_cognito/errors/get_tokens_from_refresh_token_error.py` |

### client.operations.get_user_auth_factors

- **Route**: `POST /#GetUserAuthFactors`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_user_auth_factors(x_amz_target: XAmzTargetGetUserAuthFactorsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserAuthFactorsErrorBody]`
- **Error**: `GetUserAuthFactorsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserAuthFactorsOrStr` | `amazon_cognito/models/enums/x_amz_target_get_user_auth_factors.py` |
| `GetUserAuthFactorsErrorBody` | `amazon_cognito/errors/get_user_auth_factors_error.py` |

### client.operations.get_user_pool_client_session_configuration

- **Route**: `POST /#GetUserPoolClientSessionConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_user_pool_client_session_configuration(x_amz_target: XAmzTargetGetUserPoolClientSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserPoolClientSessionConfigurationErrorBody]`
- **Error**: `GetUserPoolClientSessionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserPoolClientSessionConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_get_user_pool_client_session_configuration.py` |
| `GetUserPoolClientSessionConfigurationErrorBody` | `amazon_cognito/errors/get_user_pool_client_session_configuration_error.py` |

### client.operations.get_user_pool_session_configuration

- **Route**: `POST /#GetUserPoolSessionConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def get_user_pool_session_configuration(x_amz_target: XAmzTargetGetUserPoolSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserPoolSessionConfigurationErrorBody]`
- **Error**: `GetUserPoolSessionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserPoolSessionConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_get_user_pool_session_configuration.py` |
| `GetUserPoolSessionConfigurationErrorBody` | `amazon_cognito/errors/get_user_pool_session_configuration_error.py` |

### client.operations.global_sign_out2

- **Route**: `POST /#GlobalSignOut`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def global_sign_out2(x_amz_target: XAmzTargetGlobalSignOutOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GlobalSignOut2ErrorBody]`
- **Error**: `GlobalSignOut2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGlobalSignOutOrStr` | `amazon_cognito/models/enums/x_amz_target_global_sign_out.py` |
| `GlobalSignOut2ErrorBody` | `amazon_cognito/errors/global_sign_out2_error.py` |

### client.operations.initiate_auth2

- **Route**: `POST /#InitiateAuth`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def initiate_auth2(x_amz_target: XAmzTargetInitiateAuthOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, InitiateAuth2ErrorBody]`
- **Error**: `InitiateAuth2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetInitiateAuthOrStr` | `amazon_cognito/models/enums/x_amz_target_initiate_auth.py` |
| `InitiateAuth2ErrorBody` | `amazon_cognito/errors/initiate_auth2_error.py` |

### client.operations.list_identity_pool_usage

- **Route**: `GET /identitypools`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def list_identity_pool_usage(*, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListIdentityPoolUsageResponse`
- **Returns (raw)**: `ApiResult[ListIdentityPoolUsageResponse, ListIdentityPoolUsageErrorBody]`
- **Error**: `ListIdentityPoolUsageErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListIdentityPoolUsageResponse` | `amazon_cognito/models/list_identity_pool_usage_response.py` |
| `ListIdentityPoolUsageErrorBody` | `amazon_cognito/errors/list_identity_pool_usage_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.list_records

- **Route**: `GET /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/records`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def list_records(identity_pool_id: str, identity_id: str, dataset_name: str, *, last_sync_count: int | None = None, next_token: str | None = None, max_results: int | None = None, sync_session_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`, `dataset_name`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `dataset_name` — path `DatasetName` · `last_sync_count` — query `lastSyncCount` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `sync_session_token` — query `syncSessionToken`
- **Returns (parsed)**: `ListRecordsResponse`
- **Returns (raw)**: `ApiResult[ListRecordsResponse, ListRecordsErrorBody]`
- **Error**: `ListRecordsErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListRecordsResponse` | `amazon_cognito/models/list_records_response.py` |
| `ListRecordsErrorBody` | `amazon_cognito/errors/list_records_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.list_user_sessions

- **Route**: `POST /#ListUserSessions`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_user_sessions(x_amz_target: XAmzTargetListUserSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUserSessionsErrorBody]`
- **Error**: `ListUserSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUserSessionsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_user_sessions.py` |
| `ListUserSessionsErrorBody` | `amazon_cognito/errors/list_user_sessions_error.py` |

### client.operations.list_web_authn_credentials

- **Route**: `POST /#ListWebAuthnCredentials`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def list_web_authn_credentials(x_amz_target: XAmzTargetListWebAuthnCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListWebAuthnCredentialsErrorBody]`
- **Error**: `ListWebAuthnCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListWebAuthnCredentialsOrStr` | `amazon_cognito/models/enums/x_amz_target_list_web_authn_credentials.py` |
| `ListWebAuthnCredentialsErrorBody` | `amazon_cognito/errors/list_web_authn_credentials_error.py` |

### client.operations.lookup_developer_identity2

- **Route**: `POST /#LookupDeveloperIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def lookup_developer_identity2(x_amz_target: XAmzTargetLookupDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, LookupDeveloperIdentity2ErrorBody]`
- **Error**: `LookupDeveloperIdentity2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetLookupDeveloperIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_lookup_developer_identity.py` |
| `LookupDeveloperIdentity2ErrorBody` | `amazon_cognito/errors/lookup_developer_identity2_error.py` |

### client.operations.merge_developer_identities2

- **Route**: `POST /#MergeDeveloperIdentities`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def merge_developer_identities2(x_amz_target: XAmzTargetMergeDeveloperIdentitiesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MergeDeveloperIdentities2ErrorBody]`
- **Error**: `MergeDeveloperIdentities2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetMergeDeveloperIdentitiesOrStr` | `amazon_cognito/models/enums/x_amz_target_merge_developer_identities.py` |
| `MergeDeveloperIdentities2ErrorBody` | `amazon_cognito/errors/merge_developer_identities2_error.py` |

### client.operations.register_device

- **Route**: `POST /identitypools/{IdentityPoolId}/identity/{IdentityId}/device`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def register_device(identity_pool_id: str, identity_id: str, *, body: IdentitypoolsIdentityDeviceRequest | IdentitypoolsIdentityDeviceRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `body` — JSON body
- **Returns (parsed)**: `RegisterDeviceResponse`
- **Returns (raw)**: `ApiResult[RegisterDeviceResponse, RegisterDeviceErrorBody]`
- **Error**: `RegisterDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidConfigurationException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitypoolsIdentityDeviceRequest` | `amazon_cognito/models/identitypools_identity_device_request.py` |
| `IdentitypoolsIdentityDeviceRequestDict` | `amazon_cognito/models/identitypools_identity_device_request.py` |
| `RegisterDeviceResponse` | `amazon_cognito/models/register_device_response.py` |
| `RegisterDeviceErrorBody` | `amazon_cognito/errors/register_device_error.py` |
| `InvalidConfigurationException` | `amazon_cognito/models/invalid_configuration_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.resend_confirmation_code2

- **Route**: `POST /#ResendConfirmationCode`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def resend_confirmation_code2(x_amz_target: XAmzTargetResendConfirmationCodeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ResendConfirmationCode2ErrorBody]`
- **Error**: `ResendConfirmationCode2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetResendConfirmationCodeOrStr` | `amazon_cognito/models/enums/x_amz_target_resend_confirmation_code.py` |
| `ResendConfirmationCode2ErrorBody` | `amazon_cognito/errors/resend_confirmation_code2_error.py` |

### client.operations.respond_to_auth_challenge2

- **Route**: `POST /#RespondToAuthChallenge`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def respond_to_auth_challenge2(x_amz_target: XAmzTargetRespondToAuthChallengeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RespondToAuthChallenge2ErrorBody]`
- **Error**: `RespondToAuthChallenge2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRespondToAuthChallengeOrStr` | `amazon_cognito/models/enums/x_amz_target_respond_to_auth_challenge.py` |
| `RespondToAuthChallenge2ErrorBody` | `amazon_cognito/errors/respond_to_auth_challenge2_error.py` |

### client.operations.revoke_user_session

- **Route**: `POST /#RevokeUserSession`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def revoke_user_session(x_amz_target: XAmzTargetRevokeUserSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RevokeUserSessionErrorBody]`
- **Error**: `RevokeUserSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRevokeUserSessionOrStr` | `amazon_cognito/models/enums/x_amz_target_revoke_user_session.py` |
| `RevokeUserSessionErrorBody` | `amazon_cognito/errors/revoke_user_session_error.py` |

### client.operations.set_cognito_events

- **Route**: `POST /identitypools/{IdentityPoolId}/events`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def set_cognito_events(identity_pool_id: str, *, body: IdentitypoolsEventsRequest | IdentitypoolsEventsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, SetCognitoEventsErrorBody]`
- **Error**: `SetCognitoEventsErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncInvalidParameterException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitypoolsEventsRequest` | `amazon_cognito/models/identitypools_events_request.py` |
| `IdentitypoolsEventsRequestDict` | `amazon_cognito/models/identitypools_events_request.py` |
| `SetCognitoEventsErrorBody` | `amazon_cognito/errors/set_cognito_events_error.py` |
| `CognitoSyncInvalidParameterException` | `amazon_cognito/models/cognito_sync_invalid_parameter_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.set_identity_pool_configuration

- **Route**: `POST /identitypools/{IdentityPoolId}/configuration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def set_identity_pool_configuration(identity_pool_id: str, *, body: IdentitypoolsConfigurationRequest | IdentitypoolsConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `body` — JSON body
- **Returns (parsed)**: `SetIdentityPoolConfigurationResponse`
- **Returns (raw)**: `ApiResult[SetIdentityPoolConfigurationResponse, SetIdentityPoolConfigurationErrorBody]`
- **Error**: `SetIdentityPoolConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `CognitoSyncConcurrentModificationException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `IdentitypoolsConfigurationRequest` | `amazon_cognito/models/identitypools_configuration_request.py` |
| `IdentitypoolsConfigurationRequestDict` | `amazon_cognito/models/identitypools_configuration_request.py` |
| `SetIdentityPoolConfigurationResponse` | `amazon_cognito/models/set_identity_pool_configuration_response.py` |
| `SetIdentityPoolConfigurationErrorBody` | `amazon_cognito/errors/set_identity_pool_configuration_error.py` |
| `CognitoSyncConcurrentModificationException` | `amazon_cognito/models/cognito_sync_concurrent_modification_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.set_user_pool_client_session_configuration

- **Route**: `POST /#SetUserPoolClientSessionConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_user_pool_client_session_configuration(x_amz_target: XAmzTargetSetUserPoolClientSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUserPoolClientSessionConfigurationErrorBody]`
- **Error**: `SetUserPoolClientSessionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUserPoolClientSessionConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_set_user_pool_client_session_configuration.py` |
| `SetUserPoolClientSessionConfigurationErrorBody` | `amazon_cognito/errors/set_user_pool_client_session_configuration_error.py` |

### client.operations.set_user_pool_session_configuration

- **Route**: `POST /#SetUserPoolSessionConfiguration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def set_user_pool_session_configuration(x_amz_target: XAmzTargetSetUserPoolSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUserPoolSessionConfigurationErrorBody]`
- **Error**: `SetUserPoolSessionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUserPoolSessionConfigurationOrStr` | `amazon_cognito/models/enums/x_amz_target_set_user_pool_session_configuration.py` |
| `SetUserPoolSessionConfigurationErrorBody` | `amazon_cognito/errors/set_user_pool_session_configuration_error.py` |

### client.operations.sign_up2

- **Route**: `POST /#SignUp`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def sign_up2(x_amz_target: XAmzTargetSignUpOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SignUp2ErrorBody]`
- **Error**: `SignUp2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSignUpOrStr` | `amazon_cognito/models/enums/x_amz_target_sign_up.py` |
| `SignUp2ErrorBody` | `amazon_cognito/errors/sign_up2_error.py` |

### client.operations.start_web_authn_registration

- **Route**: `POST /#StartWebAuthnRegistration`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def start_web_authn_registration(x_amz_target: XAmzTargetStartWebAuthnRegistrationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartWebAuthnRegistrationErrorBody]`
- **Error**: `StartWebAuthnRegistrationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartWebAuthnRegistrationOrStr` | `amazon_cognito/models/enums/x_amz_target_start_web_authn_registration.py` |
| `StartWebAuthnRegistrationErrorBody` | `amazon_cognito/errors/start_web_authn_registration_error.py` |

### client.operations.subscribe_to_dataset

- **Route**: `POST /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def subscribe_to_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`, `dataset_name`, `device_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `dataset_name` — path `DatasetName` · `device_id` — path `DeviceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SubscribeToDatasetErrorBody]`
- **Error**: `SubscribeToDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidConfigurationException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscribeToDatasetErrorBody` | `amazon_cognito/errors/subscribe_to_dataset_error.py` |
| `InvalidConfigurationException` | `amazon_cognito/models/invalid_configuration_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.unlink_developer_identity2

- **Route**: `POST /#UnlinkDeveloperIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unlink_developer_identity2(x_amz_target: XAmzTargetUnlinkDeveloperIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnlinkDeveloperIdentity2ErrorBody]`
- **Error**: `UnlinkDeveloperIdentity2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnlinkDeveloperIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_unlink_developer_identity.py` |
| `UnlinkDeveloperIdentity2ErrorBody` | `amazon_cognito/errors/unlink_developer_identity2_error.py` |

### client.operations.unlink_identity2

- **Route**: `POST /#UnlinkIdentity`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def unlink_identity2(x_amz_target: XAmzTargetUnlinkIdentityOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UnlinkIdentity2ErrorBody]`
- **Error**: `UnlinkIdentity2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUnlinkIdentityOrStr` | `amazon_cognito/models/enums/x_amz_target_unlink_identity.py` |
| `UnlinkIdentity2ErrorBody` | `amazon_cognito/errors/unlink_identity2_error.py` |

### client.operations.unsubscribe_from_dataset

- **Route**: `DELETE /identitypools/{IdentityPoolId}/identities/{IdentityId}/datasets/{DatasetName}/subscriptions/{DeviceId}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_cognito_identity_provider_datasets_api`
- **Signature**: `def unsubscribe_from_dataset(identity_pool_id: str, identity_id: str, dataset_name: str, device_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `identity_pool_id`, `identity_id`, `dataset_name`, `device_id`
- **Params**: `identity_pool_id` — path `IdentityPoolId` · `identity_id` — path `IdentityId` · `dataset_name` — path `DatasetName` · `device_id` — path `DeviceId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UnsubscribeFromDatasetErrorBody]`
- **Error**: `UnsubscribeFromDatasetErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidConfigurationException` [400] · `CognitoSyncNotAuthorizedException` [403] · `CognitoSyncResourceNotFoundException` [404] · `CognitoSyncTooManyRequestsException` [429] · `CognitoSyncInternalErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UnsubscribeFromDatasetErrorBody` | `amazon_cognito/errors/unsubscribe_from_dataset_error.py` |
| `InvalidConfigurationException` | `amazon_cognito/models/invalid_configuration_exception.py` |
| `CognitoSyncNotAuthorizedException` | `amazon_cognito/models/cognito_sync_not_authorized_exception.py` |
| `CognitoSyncResourceNotFoundException` | `amazon_cognito/models/cognito_sync_resource_not_found_exception.py` |
| `CognitoSyncTooManyRequestsException` | `amazon_cognito/models/cognito_sync_too_many_requests_exception.py` |
| `CognitoSyncInternalErrorException` | `amazon_cognito/models/cognito_sync_internal_error_exception.py` |

### client.operations.update_provisioned_limit

- **Route**: `POST /#UpdateProvisionedLimit`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def update_provisioned_limit(x_amz_target: XAmzTargetUpdateProvisionedLimitOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateProvisionedLimitErrorBody]`
- **Error**: `UpdateProvisionedLimitErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateProvisionedLimitOrStr` | `amazon_cognito/models/enums/x_amz_target_update_provisioned_limit.py` |
| `UpdateProvisionedLimitErrorBody` | `amazon_cognito/errors/update_provisioned_limit_error.py` |

### client.operations.verify_software_token2

- **Route**: `POST /#VerifySoftwareToken`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def verify_software_token2(x_amz_target: XAmzTargetVerifySoftwareTokenOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifySoftwareToken2ErrorBody]`
- **Error**: `VerifySoftwareToken2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifySoftwareTokenOrStr` | `amazon_cognito/models/enums/x_amz_target_verify_software_token.py` |
| `VerifySoftwareToken2ErrorBody` | `amazon_cognito/errors/verify_software_token2_error.py` |

### client.operations.verify_user_attribute2

- **Route**: `POST /#VerifyUserAttribute`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def verify_user_attribute2(x_amz_target: XAmzTargetVerifyUserAttributeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, VerifyUserAttribute2ErrorBody]`
- **Error**: `VerifyUserAttribute2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetVerifyUserAttributeOrStr` | `amazon_cognito/models/enums/x_amz_target_verify_user_attribute.py` |
| `VerifyUserAttribute2ErrorBody` | `amazon_cognito/errors/verify_user_attribute2_error.py` |


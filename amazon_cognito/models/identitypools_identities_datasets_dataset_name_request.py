from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .record_patch import RecordPatch, RecordPatchDict


class IdentitypoolsIdentitiesDatasetsDatasetNameRequest(SdkBaseModel):
    device_id: Optional[str] = Field(default=UNSET, alias="DeviceId")
    """The unique ID generated for this device by Cognito."""

    record_patches: Optional[list[RecordPatch]] = Field(default=UNSET, alias="RecordPatches")
    """A list of patch operations."""

    sync_session_token: str = Field(alias="SyncSessionToken")
    """The SyncSessionToken returned by a previous call to ListRecords for this dataset and identity."""


class IdentitypoolsIdentitiesDatasetsDatasetNameRequestDict(TypedDict):
    device_id: NotRequired[str]
    record_patches: NotRequired[list[RecordPatchDict]]
    sync_session_token: str

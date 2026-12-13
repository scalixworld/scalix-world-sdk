from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SandboxInfo")


@_attrs_define
class SandboxInfo:
    """A sandbox as returned by create/get/list.

    Attributes:
        id (str):
        runtime (str):
        status (str): PROVISIONING | RUNNING | STOPPING | STOPPED | FAILED | EXPIRED Example: RUNNING.
        vcpus (int):
        memory_mb (int):
        disk_gb (int):
        expires_at (str):
        status_reason (None | str | Unset): Human-readable reason for the current status (set on FAILED and
            idle-stop transitions).
    """

    id: str
    runtime: str
    status: str
    vcpus: int
    memory_mb: int
    disk_gb: int
    expires_at: str
    status_reason: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        runtime = self.runtime

        status = self.status

        vcpus = self.vcpus

        memory_mb = self.memory_mb

        disk_gb = self.disk_gb

        expires_at = self.expires_at

        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "runtime": runtime,
                "status": status,
                "vcpus": vcpus,
                "memory_mb": memory_mb,
                "disk_gb": disk_gb,
                "expires_at": expires_at,
            }
        )
        if status_reason is not UNSET:
            field_dict["status_reason"] = status_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        runtime = d.pop("runtime")

        status = d.pop("status")

        vcpus = d.pop("vcpus")

        memory_mb = d.pop("memory_mb")

        disk_gb = d.pop("disk_gb")

        expires_at = d.pop("expires_at")

        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        status_reason = _parse_status_reason(d.pop("status_reason", UNSET))

        sandbox_info = cls(
            id=id,
            runtime=runtime,
            status=status,
            vcpus=vcpus,
            memory_mb=memory_mb,
            disk_gb=disk_gb,
            expires_at=expires_at,
            status_reason=status_reason,
        )

        sandbox_info.additional_properties = d
        return sandbox_info

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties

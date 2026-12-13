from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComputerInfo")


@_attrs_define
class ComputerInfo:
    """A Computer as returned by create/get/list.

    Attributes:
        id (str):
        name (str):
        image (str):
        status (str): CREATING | RUNNING | STOPPING | STOPPED | STARTING | DELETING | FAILED Example: RUNNING.
        vcpus (int):
        memory_mb (int):
        disk_gb (int):
        created_at (str):
        updated_at (str):
        status_reason (None | str | Unset): Human-readable reason for the current status (set on FAILED).
        ip_address (None | str | Unset): Private address inside your network. Reserved for the Computer's
            lifetime — the same address comes back after a stop/start.
        ssh_keys (list[str] | Unset): The OpenSSH public keys currently authorised for `root`. Public halves
            only — there is nothing secret to withhold here, and being able to read
            back what is installed is how you confirm a revocation took.
    """

    id: str
    name: str
    image: str
    status: str
    vcpus: int
    memory_mb: int
    disk_gb: int
    created_at: str
    updated_at: str
    status_reason: None | str | Unset = UNSET
    ip_address: None | str | Unset = UNSET
    ssh_keys: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        image = self.image

        status = self.status

        vcpus = self.vcpus

        memory_mb = self.memory_mb

        disk_gb = self.disk_gb

        created_at = self.created_at

        updated_at = self.updated_at

        status_reason: None | str | Unset
        if isinstance(self.status_reason, Unset):
            status_reason = UNSET
        else:
            status_reason = self.status_reason

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        ssh_keys: list[str] | Unset = UNSET
        if not isinstance(self.ssh_keys, Unset):
            ssh_keys = self.ssh_keys

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "image": image,
                "status": status,
                "vcpus": vcpus,
                "memoryMb": memory_mb,
                "diskGb": disk_gb,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )
        if status_reason is not UNSET:
            field_dict["statusReason"] = status_reason
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if ssh_keys is not UNSET:
            field_dict["sshKeys"] = ssh_keys

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        image = d.pop("image")

        status = d.pop("status")

        vcpus = d.pop("vcpus")

        memory_mb = d.pop("memoryMb")

        disk_gb = d.pop("diskGb")

        created_at = d.pop("createdAt")

        updated_at = d.pop("updatedAt")

        def _parse_status_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        status_reason = _parse_status_reason(d.pop("statusReason", UNSET))

        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))

        ssh_keys = cast("list[str]", d.pop("sshKeys", UNSET))

        computer_info = cls(
            id=id,
            name=name,
            image=image,
            status=status,
            vcpus=vcpus,
            memory_mb=memory_mb,
            disk_gb=disk_gb,
            created_at=created_at,
            updated_at=updated_at,
            status_reason=status_reason,
            ip_address=ip_address,
            ssh_keys=ssh_keys,
        )

        computer_info.additional_properties = d
        return computer_info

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

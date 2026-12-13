from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ComputerSshKeysRequest")


@_attrs_define
class ComputerSshKeysRequest:
    """Request body for replacing a Computer's authorised ssh keys.

    Attributes:
        ssh_keys (list[str]): The complete list, max 32. Not a patch: whatever you send becomes the
            whole of `authorized_keys`, and an empty array removes every key.
    """

    ssh_keys: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ssh_keys = self.ssh_keys

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "ssh_keys": ssh_keys,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ssh_keys = cast("list[str]", d.pop("ssh_keys"))

        computer_ssh_keys_request = cls(
            ssh_keys=ssh_keys,
        )

        computer_ssh_keys_request.additional_properties = d
        return computer_ssh_keys_request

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

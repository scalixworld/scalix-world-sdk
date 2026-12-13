from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ComputerFileRead")


@_attrs_define
class ComputerFileRead:
    """One file read out of a Computer.

    Attributes:
        exists (bool):
        content_b64 (str): Base64-encoded contents. Empty when `exists` is false.
        size (str): Size in bytes, as a string. Example: 2.
    """

    exists: bool
    content_b64: str
    size: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exists = self.exists

        content_b64 = self.content_b64

        size = self.size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "exists": exists,
                "content_b64": content_b64,
                "size": size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exists = d.pop("exists")

        content_b64 = d.pop("content_b64")

        size = d.pop("size")

        computer_file_read = cls(
            exists=exists,
            content_b64=content_b64,
            size=size,
        )

        computer_file_read.additional_properties = d
        return computer_file_read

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

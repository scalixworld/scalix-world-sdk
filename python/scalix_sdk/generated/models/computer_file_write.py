from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ComputerFileWrite")


@_attrs_define
class ComputerFileWrite:
    """One file to write into a Computer.

    Attributes:
        path (str): ABSOLUTE path inside the guest — relative paths are rejected with 400
            (an older guest build silently wrote them against the VM's CWD and
            reported success; audit 2026-10-21). Example: /root/hello.txt.
        content_b64 (str): Base64-encoded contents.
        mode (int | None | Unset): Unix mode, default 0644. Example: 420.
    """

    path: str
    content_b64: str
    mode: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        content_b64 = self.content_b64

        mode: int | None | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        else:
            mode = self.mode

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "path": path,
                "content_b64": content_b64,
            }
        )
        if mode is not UNSET:
            field_dict["mode"] = mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        content_b64 = d.pop("content_b64")

        def _parse_mode(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        mode = _parse_mode(d.pop("mode", UNSET))

        computer_file_write = cls(
            path=path,
            content_b64=content_b64,
            mode=mode,
        )

        computer_file_write.additional_properties = d
        return computer_file_write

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

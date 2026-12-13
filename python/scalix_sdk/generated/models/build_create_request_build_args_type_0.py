from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="BuildCreateRequestBuildArgsType0")


@_attrs_define
class BuildCreateRequestBuildArgsType0:
    """Build-time ARGs passed to the builder. Project environment variables are
    merged in as well; values sent here win. These are stored on the build
    record and readable back from `GET /v1/build/{id}`, so treat them as
    non-secret: use them for things like a public API base URL, not tokens.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build_create_request_build_args_type_0 = cls()

        build_create_request_build_args_type_0.additional_properties = d
        return build_create_request_build_args_type_0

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

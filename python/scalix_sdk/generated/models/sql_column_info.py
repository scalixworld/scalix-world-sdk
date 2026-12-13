from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SqlColumnInfo")


@_attrs_define
class SqlColumnInfo:
    """One column of a SQL result set.

    Attributes:
        name (str): Column name. Example: id.
        type_oid (int): PostgreSQL type OID. Example: 23.
        type_name (str): PostgreSQL type name. Example: int4.
    """

    name: str
    type_oid: int
    type_name: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_oid = self.type_oid

        type_name = self.type_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "type_oid": type_oid,
                "type_name": type_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_oid = d.pop("type_oid")

        type_name = d.pop("type_name")

        sql_column_info = cls(
            name=name,
            type_oid=type_oid,
            type_name=type_name,
        )

        sql_column_info.additional_properties = d
        return sql_column_info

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

from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.database_json import DatabaseJson


T = TypeVar("T", bound="ListDatabasesResponse")


@_attrs_define
class ListDatabasesResponse:
    """Databases in the project.

    Attributes:
        databases (list[DatabaseJson]):
        delete_grace_days (int | None | Unset): Days a soft-deleted database stays restorable.
    """

    databases: list[DatabaseJson]
    delete_grace_days: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        databases = []
        for databases_item_data in self.databases:
            databases_item = databases_item_data.to_dict()
            databases.append(databases_item)

        delete_grace_days: int | None | Unset
        if isinstance(self.delete_grace_days, Unset):
            delete_grace_days = UNSET
        else:
            delete_grace_days = self.delete_grace_days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "databases": databases,
            }
        )
        if delete_grace_days is not UNSET:
            field_dict["delete_grace_days"] = delete_grace_days

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.database_json import DatabaseJson

        d = dict(src_dict)
        databases = []
        _databases = d.pop("databases")
        for databases_item_data in _databases:
            databases_item = DatabaseJson.from_dict(databases_item_data)

            databases.append(databases_item)

        def _parse_delete_grace_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        delete_grace_days = _parse_delete_grace_days(d.pop("delete_grace_days", UNSET))

        list_databases_response = cls(
            databases=databases,
            delete_grace_days=delete_grace_days,
        )

        list_databases_response.additional_properties = d
        return list_databases_response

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

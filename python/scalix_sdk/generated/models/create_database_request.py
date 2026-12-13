from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateDatabaseRequest")


@_attrs_define
class CreateDatabaseRequest:
    """Request to create a ScalixNova database.

    Attributes:
        name (str): Display name, unique within the org. Example: prod.
        pg_version (None | str | Unset): PostgreSQL major version: `"16"` (default), `"17"`, or `"18"`. Accepts a
            string or number. Fixed for the life of the database — branches and
            point-in-time restores keep this major. Unsupported values return 400
            listing the supported set. Example: 18.
        isolation (None | str | Unset): Isolation tier: `"shared"` (default) or `"dedicated"` (Firecracker
            microVM; PostgreSQL 16 only, returns 501 where the tier isn't
            provisioned). Example: shared.
    """

    name: str
    pg_version: None | str | Unset = UNSET
    isolation: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        pg_version: None | str | Unset
        if isinstance(self.pg_version, Unset):
            pg_version = UNSET
        else:
            pg_version = self.pg_version

        isolation: None | str | Unset
        if isinstance(self.isolation, Unset):
            isolation = UNSET
        else:
            isolation = self.isolation

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if pg_version is not UNSET:
            field_dict["pg_version"] = pg_version
        if isolation is not UNSET:
            field_dict["isolation"] = isolation

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_pg_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        pg_version = _parse_pg_version(d.pop("pg_version", UNSET))

        def _parse_isolation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        isolation = _parse_isolation(d.pop("isolation", UNSET))

        create_database_request = cls(
            name=name,
            pg_version=pg_version,
            isolation=isolation,
        )

        create_database_request.additional_properties = d
        return create_database_request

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

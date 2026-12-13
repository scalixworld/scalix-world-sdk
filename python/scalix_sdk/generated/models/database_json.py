from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="DatabaseJson")


@_attrs_define
class DatabaseJson:
    """A ScalixNova database record.

    Attributes:
        id (str): Database id (UUID).
        name (str): Display name.
        status (str): `active` or `deleting` (soft-deleted, inside the recovery grace window). Example: active.
        isolation (str): Isolation tier: `shared` or `dedicated`. Example: shared.
        pg_version (str): PostgreSQL major version this database runs (`16`, `17`, or `18`). Example: 16.
        pg_database (None | str | Unset): Physical PostgreSQL database name (`db_<hex>`).
        tenant_id (None | str | Unset): Tenant id backing this database on the compute plane.
        created_at (None | str | Unset): RFC 3339 creation time.
        deleted_at (None | str | Unset): Soft-delete timestamp, when `status` is `deleting`.
    """

    id: str
    name: str
    status: str
    isolation: str
    pg_version: str
    pg_database: None | str | Unset = UNSET
    tenant_id: None | str | Unset = UNSET
    created_at: None | str | Unset = UNSET
    deleted_at: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        status = self.status

        isolation = self.isolation

        pg_version = self.pg_version

        pg_database: None | str | Unset
        if isinstance(self.pg_database, Unset):
            pg_database = UNSET
        else:
            pg_database = self.pg_database

        tenant_id: None | str | Unset
        if isinstance(self.tenant_id, Unset):
            tenant_id = UNSET
        else:
            tenant_id = self.tenant_id

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        deleted_at: None | str | Unset
        if isinstance(self.deleted_at, Unset):
            deleted_at = UNSET
        else:
            deleted_at = self.deleted_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "status": status,
                "isolation": isolation,
                "pg_version": pg_version,
            }
        )
        if pg_database is not UNSET:
            field_dict["pg_database"] = pg_database
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if deleted_at is not UNSET:
            field_dict["deleted_at"] = deleted_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        status = d.pop("status")

        isolation = d.pop("isolation")

        pg_version = d.pop("pg_version")

        def _parse_pg_database(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        pg_database = _parse_pg_database(d.pop("pg_database", UNSET))

        def _parse_tenant_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        tenant_id = _parse_tenant_id(d.pop("tenant_id", UNSET))

        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        created_at = _parse_created_at(d.pop("created_at", UNSET))

        def _parse_deleted_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        deleted_at = _parse_deleted_at(d.pop("deleted_at", UNSET))

        database_json = cls(
            id=id,
            name=name,
            status=status,
            isolation=isolation,
            pg_version=pg_version,
            pg_database=pg_database,
            tenant_id=tenant_id,
            created_at=created_at,
            deleted_at=deleted_at,
        )

        database_json.additional_properties = d
        return database_json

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

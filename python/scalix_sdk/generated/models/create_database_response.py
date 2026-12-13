from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="CreateDatabaseResponse")


@_attrs_define
class CreateDatabaseResponse:
    """Response from creating a database.

    Attributes:
        id (str):
        name (str):
        pg_database (str):
        tenant_id (str):
        connection_string (str): Postgres connection string (replace `YOUR_API_KEY` with an API key).
        status (str):
        isolation (str):
        pg_version (str): PostgreSQL major version the database was created on. Example: 18.
    """

    id: str
    name: str
    pg_database: str
    tenant_id: str
    connection_string: str
    status: str
    isolation: str
    pg_version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        pg_database = self.pg_database

        tenant_id = self.tenant_id

        connection_string = self.connection_string

        status = self.status

        isolation = self.isolation

        pg_version = self.pg_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "pg_database": pg_database,
                "tenant_id": tenant_id,
                "connection_string": connection_string,
                "status": status,
                "isolation": isolation,
                "pg_version": pg_version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        pg_database = d.pop("pg_database")

        tenant_id = d.pop("tenant_id")

        connection_string = d.pop("connection_string")

        status = d.pop("status")

        isolation = d.pop("isolation")

        pg_version = d.pop("pg_version")

        create_database_response = cls(
            id=id,
            name=name,
            pg_database=pg_database,
            tenant_id=tenant_id,
            connection_string=connection_string,
            status=status,
            isolation=isolation,
            pg_version=pg_version,
        )

        create_database_response.additional_properties = d
        return create_database_response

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

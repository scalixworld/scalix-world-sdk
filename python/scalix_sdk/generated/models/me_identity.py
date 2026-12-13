from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="MeIdentity")


@_attrs_define
class MeIdentity:
    """Token identity (key, type, tenancy, creator).

    Attributes:
        key_id (str):
        token_type (str):
        org_id (str):
        created_by (str):
        org_name (None | str | Unset):
        project_id (None | str | Unset):
        project_name (None | str | Unset):
        owner_email (None | str | Unset):
        owner_name (None | str | Unset):
    """

    key_id: str
    token_type: str
    org_id: str
    created_by: str
    org_name: None | str | Unset = UNSET
    project_id: None | str | Unset = UNSET
    project_name: None | str | Unset = UNSET
    owner_email: None | str | Unset = UNSET
    owner_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key_id = self.key_id

        token_type = self.token_type

        org_id = self.org_id

        created_by = self.created_by

        org_name: None | str | Unset
        if isinstance(self.org_name, Unset):
            org_name = UNSET
        else:
            org_name = self.org_name

        project_id: None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        else:
            project_id = self.project_id

        project_name: None | str | Unset
        if isinstance(self.project_name, Unset):
            project_name = UNSET
        else:
            project_name = self.project_name

        owner_email: None | str | Unset
        if isinstance(self.owner_email, Unset):
            owner_email = UNSET
        else:
            owner_email = self.owner_email

        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "key_id": key_id,
                "token_type": token_type,
                "org_id": org_id,
                "created_by": created_by,
            }
        )
        if org_name is not UNSET:
            field_dict["org_name"] = org_name
        if project_id is not UNSET:
            field_dict["project_id"] = project_id
        if project_name is not UNSET:
            field_dict["project_name"] = project_name
        if owner_email is not UNSET:
            field_dict["owner_email"] = owner_email
        if owner_name is not UNSET:
            field_dict["owner_name"] = owner_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_id = d.pop("key_id")

        token_type = d.pop("token_type")

        org_id = d.pop("org_id")

        created_by = d.pop("created_by")

        def _parse_org_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        org_name = _parse_org_name(d.pop("org_name", UNSET))

        def _parse_project_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        project_id = _parse_project_id(d.pop("project_id", UNSET))

        def _parse_project_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        project_name = _parse_project_name(d.pop("project_name", UNSET))

        def _parse_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        owner_email = _parse_owner_email(d.pop("owner_email", UNSET))

        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        owner_name = _parse_owner_name(d.pop("owner_name", UNSET))

        me_identity = cls(
            key_id=key_id,
            token_type=token_type,
            org_id=org_id,
            created_by=created_by,
            org_name=org_name,
            project_id=project_id,
            project_name=project_name,
            owner_email=owner_email,
            owner_name=owner_name,
        )

        me_identity.additional_properties = d
        return me_identity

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

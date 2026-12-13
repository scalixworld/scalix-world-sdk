from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BranchTimelineRequest")


@_attrs_define
class BranchTimelineRequest:
    """Request to branch a timeline.

    Attributes:
        new_timeline_id (None | str | Unset): Explicit id (UUID) for the new branch timeline; server-generated when
            omitted.
        branch_lsn (int | Unset): LSN to branch at; `0` (the default) branches at the latest recoverable
            point.
    """

    new_timeline_id: None | str | Unset = UNSET
    branch_lsn: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        new_timeline_id: None | str | Unset
        if isinstance(self.new_timeline_id, Unset):
            new_timeline_id = UNSET
        else:
            new_timeline_id = self.new_timeline_id

        branch_lsn = self.branch_lsn

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if new_timeline_id is not UNSET:
            field_dict["new_timeline_id"] = new_timeline_id
        if branch_lsn is not UNSET:
            field_dict["branch_lsn"] = branch_lsn

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_new_timeline_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        new_timeline_id = _parse_new_timeline_id(d.pop("new_timeline_id", UNSET))

        branch_lsn = d.pop("branch_lsn", UNSET)

        branch_timeline_request = cls(
            new_timeline_id=new_timeline_id,
            branch_lsn=branch_lsn,
        )

        branch_timeline_request.additional_properties = d
        return branch_timeline_request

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

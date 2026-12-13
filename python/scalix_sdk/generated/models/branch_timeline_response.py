from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.branch_timeline_endpoint import BranchTimelineEndpoint


T = TypeVar("T", bound="BranchTimelineResponse")


@_attrs_define
class BranchTimelineResponse:
    """A created branch, routed and ready.

    Attributes:
        timeline_id (str): The new branch timeline id.
        parent_timeline_id (str): The timeline the branch was taken from.
        branch_lsn (int): LSN the branch was taken at (`0` = latest).
        endpoint (BranchTimelineEndpoint): Connection endpoint of the branch's compute worker.
        status (str): Always `ready` on success. Example: ready.
    """

    timeline_id: str
    parent_timeline_id: str
    branch_lsn: int
    endpoint: BranchTimelineEndpoint
    status: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        timeline_id = self.timeline_id

        parent_timeline_id = self.parent_timeline_id

        branch_lsn = self.branch_lsn

        endpoint = self.endpoint.to_dict()

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "timeline_id": timeline_id,
                "parent_timeline_id": parent_timeline_id,
                "branch_lsn": branch_lsn,
                "endpoint": endpoint,
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.branch_timeline_endpoint import BranchTimelineEndpoint

        d = dict(src_dict)
        timeline_id = d.pop("timeline_id")

        parent_timeline_id = d.pop("parent_timeline_id")

        branch_lsn = d.pop("branch_lsn")

        endpoint = BranchTimelineEndpoint.from_dict(d.pop("endpoint"))

        status = d.pop("status")

        branch_timeline_response = cls(
            timeline_id=timeline_id,
            parent_timeline_id=parent_timeline_id,
            branch_lsn=branch_lsn,
            endpoint=endpoint,
            status=status,
        )

        branch_timeline_response.additional_properties = d
        return branch_timeline_response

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

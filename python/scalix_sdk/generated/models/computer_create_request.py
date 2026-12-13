from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.computer_resources import ComputerResources


T = TypeVar("T", bound="ComputerCreateRequest")


@_attrs_define
class ComputerCreateRequest:
    """Request body for creating a Computer.

    Attributes:
        name (str): Lowercase DNS label, max 63 characters. Unique per account. Example: build-box.
        image (None | str | Unset): Guest image. `ubuntu24` is the only image available today. Example: ubuntu24.
        resources (ComputerResources | None | Unset):
        ssh_keys (list[str] | None | Unset): OpenSSH public keys authorised for `root`, one per array entry, max 32.
            Optional — `exec` and the browser terminal work without one. Send the
            public half only (the `.pub` file); a private key is rejected. Example: ['ssh-ed25519 AAAAC3Nz… you@laptop'].
        region (None | str | Unset): Optional canonical region id (from `GET /v1/regions`) constraining host
            placement. The orchestrator's `CreateComputerSchema` accepts it on both
            the POST create and the by-name get-or-create; a Computer is host-bound
            for life, so the region only applies at first create. There is no
            `region_pinned` on this contract. Example: eu-central-1.
    """

    name: str
    image: None | str | Unset = UNSET
    resources: ComputerResources | None | Unset = UNSET
    ssh_keys: list[str] | None | Unset = UNSET
    region: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.computer_resources import ComputerResources

        name = self.name

        image: None | str | Unset
        if isinstance(self.image, Unset):
            image = UNSET
        else:
            image = self.image

        resources: dict[str, Any] | None | Unset
        if isinstance(self.resources, Unset):
            resources = UNSET
        elif isinstance(self.resources, ComputerResources):
            resources = self.resources.to_dict()
        else:
            resources = self.resources

        ssh_keys: list[str] | None | Unset
        if isinstance(self.ssh_keys, Unset):
            ssh_keys = UNSET
        elif isinstance(self.ssh_keys, list):
            ssh_keys = self.ssh_keys

        else:
            ssh_keys = self.ssh_keys

        region: None | str | Unset
        if isinstance(self.region, Unset):
            region = UNSET
        else:
            region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if image is not UNSET:
            field_dict["image"] = image
        if resources is not UNSET:
            field_dict["resources"] = resources
        if ssh_keys is not UNSET:
            field_dict["ssh_keys"] = ssh_keys
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.computer_resources import ComputerResources

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_image(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        image = _parse_image(d.pop("image", UNSET))

        def _parse_resources(data: object) -> ComputerResources | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                resources_type_0 = ComputerResources.from_dict(data)

                return resources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("ComputerResources | None | Unset", data)

        resources = _parse_resources(d.pop("resources", UNSET))

        def _parse_ssh_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ssh_keys_type_0 = cast("list[str]", data)

                return ssh_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("list[str] | None | Unset", data)

        ssh_keys = _parse_ssh_keys(d.pop("ssh_keys", UNSET))

        def _parse_region(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        region = _parse_region(d.pop("region", UNSET))

        computer_create_request = cls(
            name=name,
            image=image,
            resources=resources,
            ssh_keys=ssh_keys,
            region=region,
        )

        computer_create_request.additional_properties = d
        return computer_create_request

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

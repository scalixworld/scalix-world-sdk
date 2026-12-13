from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GlitchRuleCreate")


@_attrs_define
class GlitchRuleCreate:
    """A tenant-authored glitch rule creation request (doc-only mirror of the
    router's `CreateGlitchRuleBody`).

        Attributes:
            action (str): `ignore` (never a glitch for my app) or `track` (record under my label).
            match_statuses (list[int]): HTTP status codes this rule matches (100-599, 1-32 codes).
            label (None | str | Unset): Required for `track`: the tenant's own category name (becomes the group key, 1-64
                chars).
            hint (None | str | Unset): Optional: the tenant's own remediation note shown with the group (max 280 chars).
            path_prefix (None | str | Unset): Optional path prefix the rule is scoped to (must start with `/`, max 256
                chars).
            host (None | str | Unset): Optional exact host the rule is scoped to (bare hostname, max 253 chars).
    """

    action: str
    match_statuses: list[int]
    label: None | str | Unset = UNSET
    hint: None | str | Unset = UNSET
    path_prefix: None | str | Unset = UNSET
    host: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action = self.action

        match_statuses = self.match_statuses

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        hint: None | str | Unset
        if isinstance(self.hint, Unset):
            hint = UNSET
        else:
            hint = self.hint

        path_prefix: None | str | Unset
        if isinstance(self.path_prefix, Unset):
            path_prefix = UNSET
        else:
            path_prefix = self.path_prefix

        host: None | str | Unset
        if isinstance(self.host, Unset):
            host = UNSET
        else:
            host = self.host

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "action": action,
                "match_statuses": match_statuses,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if hint is not UNSET:
            field_dict["hint"] = hint
        if path_prefix is not UNSET:
            field_dict["path_prefix"] = path_prefix
        if host is not UNSET:
            field_dict["host"] = host

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        action = d.pop("action")

        match_statuses = cast("list[int]", d.pop("match_statuses"))

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_hint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        hint = _parse_hint(d.pop("hint", UNSET))

        def _parse_path_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        path_prefix = _parse_path_prefix(d.pop("path_prefix", UNSET))

        def _parse_host(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        host = _parse_host(d.pop("host", UNSET))

        glitch_rule_create = cls(
            action=action,
            match_statuses=match_statuses,
            label=label,
            hint=hint,
            path_prefix=path_prefix,
            host=host,
        )

        glitch_rule_create.additional_properties = d
        return glitch_rule_create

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

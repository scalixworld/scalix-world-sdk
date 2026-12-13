from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ComplianceCheck")


@_attrs_define
class ComplianceCheck:
    """
    Attributes:
        name (str):
        passed (bool):
        details (str):
        basis (str): How the pass was established — FAKE-05 (2026-10-31).

              "measured"  — derived from a live signal this endpoint can read
                            (a configured key, an env flag, a real probe).
              "structural"— compiled in and always true; no runtime signal exists
                            to verify it, so the pass is an assertion, not a check.

            Before this field existed, both kinds rendered as the same green tick,
            so a compliance score of 100% could not be distinguished from a set of
            unexamined literals. Additive and optional for consumers: existing
            readers ignore unknown fields.
    """

    name: str
    passed: bool
    details: str
    basis: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        passed = self.passed

        details = self.details

        basis = self.basis

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "passed": passed,
                "details": details,
                "basis": basis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        passed = d.pop("passed")

        details = d.pop("details")

        basis = d.pop("basis")

        compliance_check = cls(
            name=name,
            passed=passed,
            details=details,
            basis=basis,
        )

        compliance_check.additional_properties = d
        return compliance_check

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

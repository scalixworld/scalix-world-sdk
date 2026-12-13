from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="TaxInfoRequest")


@_attrs_define
class TaxInfoRequest:
    """Tax-info update (GST/VAT registration details).

    Attributes:
        tax_type (str): Tax type ("gst", "vat", …). Example: gst.
        tax_id (str): Tax identification number. Example: 27AABCU9603R1ZM.
        country_code (str): ISO country code. Example: IN.
        business_name (None | str | Unset): Registered business name.
        state_code (None | str | Unset): State/province code.
        vat_id (None | str | Unset): VAT number (EU).
        reverse_charge (bool | Unset): Reverse-charge applies (B2B intra-EU).
        export_lut (bool | Unset): Export LUT applies (India exports).
        exempt (bool | Unset): The org is tax-exempt.
    """

    tax_type: str
    tax_id: str
    country_code: str
    business_name: None | str | Unset = UNSET
    state_code: None | str | Unset = UNSET
    vat_id: None | str | Unset = UNSET
    reverse_charge: bool | Unset = UNSET
    export_lut: bool | Unset = UNSET
    exempt: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tax_type = self.tax_type

        tax_id = self.tax_id

        country_code = self.country_code

        business_name: None | str | Unset
        if isinstance(self.business_name, Unset):
            business_name = UNSET
        else:
            business_name = self.business_name

        state_code: None | str | Unset
        if isinstance(self.state_code, Unset):
            state_code = UNSET
        else:
            state_code = self.state_code

        vat_id: None | str | Unset
        if isinstance(self.vat_id, Unset):
            vat_id = UNSET
        else:
            vat_id = self.vat_id

        reverse_charge = self.reverse_charge

        export_lut = self.export_lut

        exempt = self.exempt

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tax_type": tax_type,
                "tax_id": tax_id,
                "country_code": country_code,
            }
        )
        if business_name is not UNSET:
            field_dict["business_name"] = business_name
        if state_code is not UNSET:
            field_dict["state_code"] = state_code
        if vat_id is not UNSET:
            field_dict["vat_id"] = vat_id
        if reverse_charge is not UNSET:
            field_dict["reverse_charge"] = reverse_charge
        if export_lut is not UNSET:
            field_dict["export_lut"] = export_lut
        if exempt is not UNSET:
            field_dict["exempt"] = exempt

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        tax_type = d.pop("tax_type")

        tax_id = d.pop("tax_id")

        country_code = d.pop("country_code")

        def _parse_business_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        business_name = _parse_business_name(d.pop("business_name", UNSET))

        def _parse_state_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        state_code = _parse_state_code(d.pop("state_code", UNSET))

        def _parse_vat_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        vat_id = _parse_vat_id(d.pop("vat_id", UNSET))

        reverse_charge = d.pop("reverse_charge", UNSET)

        export_lut = d.pop("export_lut", UNSET)

        exempt = d.pop("exempt", UNSET)

        tax_info_request = cls(
            tax_type=tax_type,
            tax_id=tax_id,
            country_code=country_code,
            business_name=business_name,
            state_code=state_code,
            vat_id=vat_id,
            reverse_charge=reverse_charge,
            export_lut=export_lut,
            exempt=exempt,
        )

        tax_info_request.additional_properties = d
        return tax_info_request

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

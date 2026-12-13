from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.event_subscription_type import EventSubscriptionType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_event_subscription_request_config import (
        CreateEventSubscriptionRequestConfig,
    )
    from ..models.create_event_subscription_request_filter_type_0 import (
        CreateEventSubscriptionRequestFilterType0,
    )


T = TypeVar("T", bound="CreateEventSubscriptionRequest")


@_attrs_define
class CreateEventSubscriptionRequest:
    """Create a subscription. `config` is REQUIRED and its shape depends on
    `sub_type` (the contract previously said bare `object`). Mirrors
    `eventbus::api::CreateSubscriptionRequest`.

        Attributes:
            sub_type (EventSubscriptionType): Delivery kind for an event subscription.
            config (CreateEventSubscriptionRequestConfig): webhook: `{"url": "<public https url>"}` required (SSRF-validated
                at
                create and re-pinned at delivery), optional `"secret"` → HMAC header
                `x-scalix-signature`, optional `"headers"` (string map).
                function: `{"function_id": "<id>"}` required.
            filter_ (CreateEventSubscriptionRequestFilterType0 | None | Unset): Optional event-payload filter.
            max_retries (int | Unset): Per-delivery retry budget. Example: 3.
    """

    sub_type: EventSubscriptionType
    config: CreateEventSubscriptionRequestConfig
    filter_: CreateEventSubscriptionRequestFilterType0 | None | Unset = UNSET
    max_retries: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_event_subscription_request_filter_type_0 import (
            CreateEventSubscriptionRequestFilterType0,
        )

        sub_type = self.sub_type.value

        config = self.config.to_dict()

        filter_: dict[str, Any] | None | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        elif isinstance(self.filter_, CreateEventSubscriptionRequestFilterType0):
            filter_ = self.filter_.to_dict()
        else:
            filter_ = self.filter_

        max_retries = self.max_retries

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sub_type": sub_type,
                "config": config,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if max_retries is not UNSET:
            field_dict["max_retries"] = max_retries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_event_subscription_request_config import (
            CreateEventSubscriptionRequestConfig,
        )
        from ..models.create_event_subscription_request_filter_type_0 import (
            CreateEventSubscriptionRequestFilterType0,
        )

        d = dict(src_dict)
        sub_type = EventSubscriptionType(d.pop("sub_type"))

        config = CreateEventSubscriptionRequestConfig.from_dict(d.pop("config"))

        def _parse_filter_(
            data: object,
        ) -> CreateEventSubscriptionRequestFilterType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                filter_type_0 = CreateEventSubscriptionRequestFilterType0.from_dict(data)

                return filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("CreateEventSubscriptionRequestFilterType0 | None | Unset", data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        max_retries = d.pop("max_retries", UNSET)

        create_event_subscription_request = cls(
            sub_type=sub_type,
            config=config,
            filter_=filter_,
            max_retries=max_retries,
        )

        create_event_subscription_request.additional_properties = d
        return create_event_subscription_request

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

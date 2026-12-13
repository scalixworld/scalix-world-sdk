from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.run_service_update_request_env_type_0 import RunServiceUpdateRequestEnvType0
    from ..models.run_service_update_request_rollout_stages_type_0 import (
        RunServiceUpdateRequestRolloutStagesType0,
    )


T = TypeVar("T", bound="RunServiceUpdateRequest")


@_attrs_define
class RunServiceUpdateRequest:
    """Changes to apply to an existing Scalix Run service.

    Every field is optional; omitted fields are left as-is. Changing
    `image_ref` is what triggers a new revision and a rollout.

        Attributes:
            image_ref (None | str | Unset):
            env (None | RunServiceUpdateRequestEnvType0 | Unset):
            memory_mb (int | None | Unset):  Example: 512.
            vcpus (int | None | Unset):
            min_instances (int | None | Unset):
            max_instances (int | None | Unset):
            target_concurrency (int | None | Unset):
            scale_down_delay_secs (int | None | Unset):
            health_check_path (None | str | Unset):
            timeout_secs (int | None | Unset):
            rollout_strategy (None | str | Unset): Strategy for the rollout this update triggers. Example: health_gated.
            rollout_stages (None | RunServiceUpdateRequestRolloutStagesType0 | Unset): Canary stages, e.g.
                `[{"pct":10,"soak_secs":60}]`.
            ready_threshold (int | None | Unset): Instances that must pass the probe before the revision is promoted.
                Example: 3.
            gate_deadline_secs (int | None | Unset): Seconds the new revision has to pass its readiness gate before it is
                rolled back to the previous revision. Raise it for apps with a slow cold
                start (model loading, large runtimes) - a revision that boots fine but
                warms up slowly is otherwise reverted, leaving the older revision
                serving with its own resource settings. Example: 300.
    """

    image_ref: None | str | Unset = UNSET
    env: None | RunServiceUpdateRequestEnvType0 | Unset = UNSET
    memory_mb: int | None | Unset = UNSET
    vcpus: int | None | Unset = UNSET
    min_instances: int | None | Unset = UNSET
    max_instances: int | None | Unset = UNSET
    target_concurrency: int | None | Unset = UNSET
    scale_down_delay_secs: int | None | Unset = UNSET
    health_check_path: None | str | Unset = UNSET
    timeout_secs: int | None | Unset = UNSET
    rollout_strategy: None | str | Unset = UNSET
    rollout_stages: None | RunServiceUpdateRequestRolloutStagesType0 | Unset = UNSET
    ready_threshold: int | None | Unset = UNSET
    gate_deadline_secs: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.run_service_update_request_env_type_0 import RunServiceUpdateRequestEnvType0
        from ..models.run_service_update_request_rollout_stages_type_0 import (
            RunServiceUpdateRequestRolloutStagesType0,
        )

        image_ref: None | str | Unset
        if isinstance(self.image_ref, Unset):
            image_ref = UNSET
        else:
            image_ref = self.image_ref

        env: dict[str, Any] | None | Unset
        if isinstance(self.env, Unset):
            env = UNSET
        elif isinstance(self.env, RunServiceUpdateRequestEnvType0):
            env = self.env.to_dict()
        else:
            env = self.env

        memory_mb: int | None | Unset
        if isinstance(self.memory_mb, Unset):
            memory_mb = UNSET
        else:
            memory_mb = self.memory_mb

        vcpus: int | None | Unset
        if isinstance(self.vcpus, Unset):
            vcpus = UNSET
        else:
            vcpus = self.vcpus

        min_instances: int | None | Unset
        if isinstance(self.min_instances, Unset):
            min_instances = UNSET
        else:
            min_instances = self.min_instances

        max_instances: int | None | Unset
        if isinstance(self.max_instances, Unset):
            max_instances = UNSET
        else:
            max_instances = self.max_instances

        target_concurrency: int | None | Unset
        if isinstance(self.target_concurrency, Unset):
            target_concurrency = UNSET
        else:
            target_concurrency = self.target_concurrency

        scale_down_delay_secs: int | None | Unset
        if isinstance(self.scale_down_delay_secs, Unset):
            scale_down_delay_secs = UNSET
        else:
            scale_down_delay_secs = self.scale_down_delay_secs

        health_check_path: None | str | Unset
        if isinstance(self.health_check_path, Unset):
            health_check_path = UNSET
        else:
            health_check_path = self.health_check_path

        timeout_secs: int | None | Unset
        if isinstance(self.timeout_secs, Unset):
            timeout_secs = UNSET
        else:
            timeout_secs = self.timeout_secs

        rollout_strategy: None | str | Unset
        if isinstance(self.rollout_strategy, Unset):
            rollout_strategy = UNSET
        else:
            rollout_strategy = self.rollout_strategy

        rollout_stages: dict[str, Any] | None | Unset
        if isinstance(self.rollout_stages, Unset):
            rollout_stages = UNSET
        elif isinstance(self.rollout_stages, RunServiceUpdateRequestRolloutStagesType0):
            rollout_stages = self.rollout_stages.to_dict()
        else:
            rollout_stages = self.rollout_stages

        ready_threshold: int | None | Unset
        if isinstance(self.ready_threshold, Unset):
            ready_threshold = UNSET
        else:
            ready_threshold = self.ready_threshold

        gate_deadline_secs: int | None | Unset
        if isinstance(self.gate_deadline_secs, Unset):
            gate_deadline_secs = UNSET
        else:
            gate_deadline_secs = self.gate_deadline_secs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if image_ref is not UNSET:
            field_dict["image_ref"] = image_ref
        if env is not UNSET:
            field_dict["env"] = env
        if memory_mb is not UNSET:
            field_dict["memory_mb"] = memory_mb
        if vcpus is not UNSET:
            field_dict["vcpus"] = vcpus
        if min_instances is not UNSET:
            field_dict["min_instances"] = min_instances
        if max_instances is not UNSET:
            field_dict["max_instances"] = max_instances
        if target_concurrency is not UNSET:
            field_dict["target_concurrency"] = target_concurrency
        if scale_down_delay_secs is not UNSET:
            field_dict["scale_down_delay_secs"] = scale_down_delay_secs
        if health_check_path is not UNSET:
            field_dict["health_check_path"] = health_check_path
        if timeout_secs is not UNSET:
            field_dict["timeout_secs"] = timeout_secs
        if rollout_strategy is not UNSET:
            field_dict["rollout_strategy"] = rollout_strategy
        if rollout_stages is not UNSET:
            field_dict["rollout_stages"] = rollout_stages
        if ready_threshold is not UNSET:
            field_dict["ready_threshold"] = ready_threshold
        if gate_deadline_secs is not UNSET:
            field_dict["gate_deadline_secs"] = gate_deadline_secs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.run_service_update_request_env_type_0 import RunServiceUpdateRequestEnvType0
        from ..models.run_service_update_request_rollout_stages_type_0 import (
            RunServiceUpdateRequestRolloutStagesType0,
        )

        d = dict(src_dict)

        def _parse_image_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        image_ref = _parse_image_ref(d.pop("image_ref", UNSET))

        def _parse_env(data: object) -> None | RunServiceUpdateRequestEnvType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                env_type_0 = RunServiceUpdateRequestEnvType0.from_dict(data)

                return env_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("None | RunServiceUpdateRequestEnvType0 | Unset", data)

        env = _parse_env(d.pop("env", UNSET))

        def _parse_memory_mb(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        memory_mb = _parse_memory_mb(d.pop("memory_mb", UNSET))

        def _parse_vcpus(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        vcpus = _parse_vcpus(d.pop("vcpus", UNSET))

        def _parse_min_instances(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        min_instances = _parse_min_instances(d.pop("min_instances", UNSET))

        def _parse_max_instances(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        max_instances = _parse_max_instances(d.pop("max_instances", UNSET))

        def _parse_target_concurrency(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        target_concurrency = _parse_target_concurrency(d.pop("target_concurrency", UNSET))

        def _parse_scale_down_delay_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        scale_down_delay_secs = _parse_scale_down_delay_secs(d.pop("scale_down_delay_secs", UNSET))

        def _parse_health_check_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        health_check_path = _parse_health_check_path(d.pop("health_check_path", UNSET))

        def _parse_timeout_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        timeout_secs = _parse_timeout_secs(d.pop("timeout_secs", UNSET))

        def _parse_rollout_strategy(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        rollout_strategy = _parse_rollout_strategy(d.pop("rollout_strategy", UNSET))

        def _parse_rollout_stages(
            data: object,
        ) -> None | RunServiceUpdateRequestRolloutStagesType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                rollout_stages_type_0 = RunServiceUpdateRequestRolloutStagesType0.from_dict(data)

                return rollout_stages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("None | RunServiceUpdateRequestRolloutStagesType0 | Unset", data)

        rollout_stages = _parse_rollout_stages(d.pop("rollout_stages", UNSET))

        def _parse_ready_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        ready_threshold = _parse_ready_threshold(d.pop("ready_threshold", UNSET))

        def _parse_gate_deadline_secs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        gate_deadline_secs = _parse_gate_deadline_secs(d.pop("gate_deadline_secs", UNSET))

        run_service_update_request = cls(
            image_ref=image_ref,
            env=env,
            memory_mb=memory_mb,
            vcpus=vcpus,
            min_instances=min_instances,
            max_instances=max_instances,
            target_concurrency=target_concurrency,
            scale_down_delay_secs=scale_down_delay_secs,
            health_check_path=health_check_path,
            timeout_secs=timeout_secs,
            rollout_strategy=rollout_strategy,
            rollout_stages=rollout_stages,
            ready_threshold=ready_threshold,
            gate_deadline_secs=gate_deadline_secs,
        )

        run_service_update_request.additional_properties = d
        return run_service_update_request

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

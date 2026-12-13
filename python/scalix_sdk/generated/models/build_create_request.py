from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.build_create_request_build_args_type_0 import BuildCreateRequestBuildArgsType0


T = TypeVar("T", bound="BuildCreateRequest")


@_attrs_define
class BuildCreateRequest:
    """A source build to start.

    Attributes:
        source_type (str): Where the source comes from: `git` or `tarball`. Example: git.
        source_url (None | str | Unset): Repository or archive URL. Must be reachable from the builder. Example:
            https://github.com/acme/api.git.
        source_ref (None | str | Unset): Branch, tag or commit to build. Defaults to `main`. This is the branch
            field: `git_ref` is not recognised and is ignored if sent. Example: main.
        auth_token (None | str | Unset): Credential for a private repository, used as the password in the clone
            URL. A fine-grained token with read-only Contents access on that one
            repository is enough. It is held in memory for the build only: never
            stored, never written to build logs or error messages. Omit this when
            the Scalix GitHub App is installed for the project - a short-lived
            installation token is then minted per build and injected automatically.
        dockerfile_path (None | str | Unset): Path to the Dockerfile within the source tree. Auto-detected if omitted.
            Example: Dockerfile.
        image_tag (None | str | Unset): Tag for the resulting image. Auto-generated if omitted. Example: api:1.4.0.
        build_args (BuildCreateRequestBuildArgsType0 | None | Unset): Build-time ARGs passed to the builder. Project
            environment variables are
            merged in as well; values sent here win. These are stored on the build
            record and readable back from `GET /v1/build/{id}`, so treat them as
            non-secret: use them for things like a public API base URL, not tokens.
        timeout_seconds (int | None | Unset): Build timeout in seconds. Default 600, maximum 3600. Example: 600.
    """

    source_type: str
    source_url: None | str | Unset = UNSET
    source_ref: None | str | Unset = UNSET
    auth_token: None | str | Unset = UNSET
    dockerfile_path: None | str | Unset = UNSET
    image_tag: None | str | Unset = UNSET
    build_args: BuildCreateRequestBuildArgsType0 | None | Unset = UNSET
    timeout_seconds: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.build_create_request_build_args_type_0 import BuildCreateRequestBuildArgsType0

        source_type = self.source_type

        source_url: None | str | Unset
        if isinstance(self.source_url, Unset):
            source_url = UNSET
        else:
            source_url = self.source_url

        source_ref: None | str | Unset
        if isinstance(self.source_ref, Unset):
            source_ref = UNSET
        else:
            source_ref = self.source_ref

        auth_token: None | str | Unset
        if isinstance(self.auth_token, Unset):
            auth_token = UNSET
        else:
            auth_token = self.auth_token

        dockerfile_path: None | str | Unset
        if isinstance(self.dockerfile_path, Unset):
            dockerfile_path = UNSET
        else:
            dockerfile_path = self.dockerfile_path

        image_tag: None | str | Unset
        if isinstance(self.image_tag, Unset):
            image_tag = UNSET
        else:
            image_tag = self.image_tag

        build_args: dict[str, Any] | None | Unset
        if isinstance(self.build_args, Unset):
            build_args = UNSET
        elif isinstance(self.build_args, BuildCreateRequestBuildArgsType0):
            build_args = self.build_args.to_dict()
        else:
            build_args = self.build_args

        timeout_seconds: int | None | Unset
        if isinstance(self.timeout_seconds, Unset):
            timeout_seconds = UNSET
        else:
            timeout_seconds = self.timeout_seconds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source_type": source_type,
            }
        )
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if source_ref is not UNSET:
            field_dict["source_ref"] = source_ref
        if auth_token is not UNSET:
            field_dict["auth_token"] = auth_token
        if dockerfile_path is not UNSET:
            field_dict["dockerfile_path"] = dockerfile_path
        if image_tag is not UNSET:
            field_dict["image_tag"] = image_tag
        if build_args is not UNSET:
            field_dict["build_args"] = build_args
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.build_create_request_build_args_type_0 import BuildCreateRequestBuildArgsType0

        d = dict(src_dict)
        source_type = d.pop("source_type")

        def _parse_source_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        source_url = _parse_source_url(d.pop("source_url", UNSET))

        def _parse_source_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        source_ref = _parse_source_ref(d.pop("source_ref", UNSET))

        def _parse_auth_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        auth_token = _parse_auth_token(d.pop("auth_token", UNSET))

        def _parse_dockerfile_path(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        dockerfile_path = _parse_dockerfile_path(d.pop("dockerfile_path", UNSET))

        def _parse_image_tag(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("None | str | Unset", data)

        image_tag = _parse_image_tag(d.pop("image_tag", UNSET))

        def _parse_build_args(data: object) -> BuildCreateRequestBuildArgsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                build_args_type_0 = BuildCreateRequestBuildArgsType0.from_dict(data)

                return build_args_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast("BuildCreateRequestBuildArgsType0 | None | Unset", data)

        build_args = _parse_build_args(d.pop("build_args", UNSET))

        def _parse_timeout_seconds(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast("int | None | Unset", data)

        timeout_seconds = _parse_timeout_seconds(d.pop("timeout_seconds", UNSET))

        build_create_request = cls(
            source_type=source_type,
            source_url=source_url,
            source_ref=source_ref,
            auth_token=auth_token,
            dockerfile_path=dockerfile_path,
            image_tag=image_tag,
            build_args=build_args,
            timeout_seconds=timeout_seconds,
        )

        build_create_request.additional_properties = d
        return build_create_request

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

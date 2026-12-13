from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.sandbox_create_request import SandboxCreateRequest
from ...models.sandbox_info import SandboxInfo
from ...types import Response


def _get_kwargs(
    *,
    body: SandboxCreateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/sandboxes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | SandboxInfo | None:
    if response.status_code == 201:
        response_201 = SandboxInfo.from_dict(response.json())

        return response_201

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | SandboxInfo]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: SandboxCreateRequest,
) -> Response[ErrorResponse | SandboxInfo]:
    """Create an ephemeral sandbox.

     Boots an isolated microVM. Ephemeral sandboxes are disposable: they stop
    at their idle or hard timeout and nothing on the rootfs persists past
    stop. Compute is billed per vCPU-hour and GiB-hour of allocation while
    running.

    Args:
        body (SandboxCreateRequest): Request body for creating an ephemeral sandbox.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SandboxInfo]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: SandboxCreateRequest,
) -> ErrorResponse | SandboxInfo | None:
    """Create an ephemeral sandbox.

     Boots an isolated microVM. Ephemeral sandboxes are disposable: they stop
    at their idle or hard timeout and nothing on the rootfs persists past
    stop. Compute is billed per vCPU-hour and GiB-hour of allocation while
    running.

    Args:
        body (SandboxCreateRequest): Request body for creating an ephemeral sandbox.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SandboxInfo
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: SandboxCreateRequest,
) -> Response[ErrorResponse | SandboxInfo]:
    """Create an ephemeral sandbox.

     Boots an isolated microVM. Ephemeral sandboxes are disposable: they stop
    at their idle or hard timeout and nothing on the rootfs persists past
    stop. Compute is billed per vCPU-hour and GiB-hour of allocation while
    running.

    Args:
        body (SandboxCreateRequest): Request body for creating an ephemeral sandbox.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | SandboxInfo]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: SandboxCreateRequest,
) -> ErrorResponse | SandboxInfo | None:
    """Create an ephemeral sandbox.

     Boots an isolated microVM. Ephemeral sandboxes are disposable: they stop
    at their idle or hard timeout and nothing on the rootfs persists past
    stop. Compute is billed per vCPU-hour and GiB-hour of allocation while
    running.

    Args:
        body (SandboxCreateRequest): Request body for creating an ephemeral sandbox.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | SandboxInfo
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed

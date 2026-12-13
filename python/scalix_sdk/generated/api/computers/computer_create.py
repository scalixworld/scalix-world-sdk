from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.computer_create_request import ComputerCreateRequest
from ...models.computer_info import ComputerInfo
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: ComputerCreateRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/computers",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ComputerInfo | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = ComputerInfo.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 402:
        response_402 = ErrorResponse.from_dict(response.json())

        return response_402

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ComputerInfo | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ComputerCreateRequest,
) -> Response[ComputerInfo | ErrorResponse]:
    """Create a Computer.

     Boots a persistent Linux machine and returns once it is provisioning. The
    root disk survives stop/start and is only reclaimed by DELETE. Billed per
    start, per vCPU-hour and GiB-hour (RAM is binary gigabytes, 1024 MiB) while
    running, and per GB-month of disk (decimal, bytes / 1e9)
    for as long as the Computer exists.

    Args:
        body (ComputerCreateRequest): Request body for creating a Computer.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ComputerInfo | ErrorResponse]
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
    body: ComputerCreateRequest,
) -> ComputerInfo | ErrorResponse | None:
    """Create a Computer.

     Boots a persistent Linux machine and returns once it is provisioning. The
    root disk survives stop/start and is only reclaimed by DELETE. Billed per
    start, per vCPU-hour and GiB-hour (RAM is binary gigabytes, 1024 MiB) while
    running, and per GB-month of disk (decimal, bytes / 1e9)
    for as long as the Computer exists.

    Args:
        body (ComputerCreateRequest): Request body for creating a Computer.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ComputerInfo | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ComputerCreateRequest,
) -> Response[ComputerInfo | ErrorResponse]:
    """Create a Computer.

     Boots a persistent Linux machine and returns once it is provisioning. The
    root disk survives stop/start and is only reclaimed by DELETE. Billed per
    start, per vCPU-hour and GiB-hour (RAM is binary gigabytes, 1024 MiB) while
    running, and per GB-month of disk (decimal, bytes / 1e9)
    for as long as the Computer exists.

    Args:
        body (ComputerCreateRequest): Request body for creating a Computer.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ComputerInfo | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ComputerCreateRequest,
) -> ComputerInfo | ErrorResponse | None:
    """Create a Computer.

     Boots a persistent Linux machine and returns once it is provisioning. The
    root disk survives stop/start and is only reclaimed by DELETE. Billed per
    start, per vCPU-hour and GiB-hour (RAM is binary gigabytes, 1024 MiB) while
    running, and per GB-month of disk (decimal, bytes / 1e9)
    for as long as the Computer exists.

    Args:
        body (ComputerCreateRequest): Request body for creating a Computer.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ComputerInfo | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed

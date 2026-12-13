from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.computer_info import ComputerInfo
from ...models.computer_ssh_keys_request import ComputerSshKeysRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: ComputerSshKeysRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/computers/{id}/ssh-keys".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ComputerInfo | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ComputerInfo.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 502:
        response_502 = ErrorResponse.from_dict(response.json())

        return response_502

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
    id: str,
    *,
    client: AuthenticatedClient,
    body: ComputerSshKeysRequest,
) -> Response[ComputerInfo | ErrorResponse]:
    """Replace a Computer's authorised ssh keys.

     Sends the whole list every time, so removing a key is the same operation as
    adding one. On a RUNNING machine the change applies immediately — a
    revoked key stops working now, not at the next restart. On a stopped
    machine it is stored and delivered when it next boots.

    Args:
        id (str):
        body (ComputerSshKeysRequest): Request body for replacing a Computer's authorised ssh
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ComputerInfo | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ComputerSshKeysRequest,
) -> ComputerInfo | ErrorResponse | None:
    """Replace a Computer's authorised ssh keys.

     Sends the whole list every time, so removing a key is the same operation as
    adding one. On a RUNNING machine the change applies immediately — a
    revoked key stops working now, not at the next restart. On a stopped
    machine it is stored and delivered when it next boots.

    Args:
        id (str):
        body (ComputerSshKeysRequest): Request body for replacing a Computer's authorised ssh
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ComputerInfo | ErrorResponse
    """

    return sync_detailed(
        id=id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ComputerSshKeysRequest,
) -> Response[ComputerInfo | ErrorResponse]:
    """Replace a Computer's authorised ssh keys.

     Sends the whole list every time, so removing a key is the same operation as
    adding one. On a RUNNING machine the change applies immediately — a
    revoked key stops working now, not at the next restart. On a stopped
    machine it is stored and delivered when it next boots.

    Args:
        id (str):
        body (ComputerSshKeysRequest): Request body for replacing a Computer's authorised ssh
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ComputerInfo | ErrorResponse]
    """

    kwargs = _get_kwargs(
        id=id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    id: str,
    *,
    client: AuthenticatedClient,
    body: ComputerSshKeysRequest,
) -> ComputerInfo | ErrorResponse | None:
    """Replace a Computer's authorised ssh keys.

     Sends the whole list every time, so removing a key is the same operation as
    adding one. On a RUNNING machine the change applies immediately — a
    revoked key stops working now, not at the next restart. On a stopped
    machine it is stored and delivered when it next boots.

    Args:
        id (str):
        body (ComputerSshKeysRequest): Request body for replacing a Computer's authorised ssh
            keys.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ComputerInfo | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed

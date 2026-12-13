from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_event_subscription_request import CreateEventSubscriptionRequest
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    id: str,
    *,
    body: CreateEventSubscriptionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/events/topics/{id}/subscriptions".format(
            id=quote(str(id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Any | ErrorResponse | None:
    if response.status_code == 201:
        response_201 = cast("Any", None)
        return response_201

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = ErrorResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Any | ErrorResponse]:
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
    body: CreateEventSubscriptionRequest,
) -> Response[Any | ErrorResponse]:
    """Create a subscription.

     Creates a subscription that delivers a topic's events to an endpoint.

    Args:
        id (str):
        body (CreateEventSubscriptionRequest): Create a subscription. `config` is REQUIRED and its
            shape depends on
            `sub_type` (the contract previously said bare `object`). Mirrors
            `eventbus::api::CreateSubscriptionRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
    body: CreateEventSubscriptionRequest,
) -> Any | ErrorResponse | None:
    """Create a subscription.

     Creates a subscription that delivers a topic's events to an endpoint.

    Args:
        id (str):
        body (CreateEventSubscriptionRequest): Create a subscription. `config` is REQUIRED and its
            shape depends on
            `sub_type` (the contract previously said bare `object`). Mirrors
            `eventbus::api::CreateSubscriptionRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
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
    body: CreateEventSubscriptionRequest,
) -> Response[Any | ErrorResponse]:
    """Create a subscription.

     Creates a subscription that delivers a topic's events to an endpoint.

    Args:
        id (str):
        body (CreateEventSubscriptionRequest): Create a subscription. `config` is REQUIRED and its
            shape depends on
            `sub_type` (the contract previously said bare `object`). Mirrors
            `eventbus::api::CreateSubscriptionRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any | ErrorResponse]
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
    body: CreateEventSubscriptionRequest,
) -> Any | ErrorResponse | None:
    """Create a subscription.

     Creates a subscription that delivers a topic's events to an endpoint.

    Args:
        id (str):
        body (CreateEventSubscriptionRequest): Create a subscription. `config` is REQUIRED and its
            shape depends on
            `sub_type` (the contract previously said bare `object`). Mirrors
            `eventbus::api::CreateSubscriptionRequest`.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Any | ErrorResponse
    """

    return (
        await asyncio_detailed(
            id=id,
            client=client,
            body=body,
        )
    ).parsed

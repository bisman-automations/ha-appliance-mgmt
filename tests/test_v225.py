"""2.2.5: a brief "unavailable" no longer ends a running cycle."""

from __future__ import annotations

from datetime import timedelta

from freezegun.api import FrozenDateTimeFactory
from pytest_homeassistant_custom_component.common import async_fire_time_changed

from homeassistant.core import HomeAssistant

from .test_flow_and_coordinator import _create_entry, _set, setup_devices  # noqa: F401

STATUS = "sensor.laundry_room_washer_status"


async def _start(hass: HomeAssistant, setup_devices) -> list:  # noqa: F811
    washer, phone, calls = setup_devices
    await _create_entry(hass, washer, phone)
    _set(hass, "time_remaining", "60")
    _set(hass, "state", "Run")
    await hass.async_block_till_done()
    assert hass.states.get(STATUS).state == "running"
    return calls


async def test_short_dropout_keeps_cycle(
    hass: HomeAssistant,
    setup_devices,  # noqa: F811
    freezer: FrozenDateTimeFactory,
) -> None:
    calls = await _start(hass, setup_devices)
    sent = len(calls)

    _set(hass, "state", "unavailable")
    await hass.async_block_till_done()
    freezer.tick(timedelta(minutes=3))
    async_fire_time_changed(hass)
    await hass.async_block_till_done()
    # Nothing ended: no final notification, no clear, still running.
    assert len(calls) == sent
    assert hass.states.get(STATUS).state == "running"

    _set(hass, "state", "Run")
    await hass.async_block_till_done()
    assert hass.states.get(STATUS).state == "running"
    assert not any(
        call.data.get("message") == "clear_notification" for call in calls[sent:]
    )


async def test_long_dropout_ends_cycle(
    hass: HomeAssistant,
    setup_devices,  # noqa: F811
    freezer: FrozenDateTimeFactory,
) -> None:
    await _start(hass, setup_devices)

    _set(hass, "state", "unavailable")
    await hass.async_block_till_done()
    for _ in range(11):
        freezer.tick(timedelta(minutes=1))
        async_fire_time_changed(hass)
        await hass.async_block_till_done()
    assert hass.states.get(STATUS).state != "running"


async def test_dropout_while_idle_changes_nothing(
    hass: HomeAssistant,
    setup_devices,  # noqa: F811
) -> None:
    washer, phone, calls = setup_devices
    await _create_entry(hass, washer, phone)
    _set(hass, "state", "unavailable")
    await hass.async_block_till_done()
    assert hass.states.get(STATUS).state == "idle"
    assert calls == []

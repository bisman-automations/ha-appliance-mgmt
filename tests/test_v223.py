"""2.2.3: the "can't send to a phone" repair is fixed from the issue."""

from __future__ import annotations

from datetime import timedelta

from pytest_homeassistant_custom_component.common import async_mock_service

from custom_components.appliance_mgmt.const import DOMAIN
from custom_components.appliance_mgmt.health import GONE_PHONE
from custom_components.appliance_mgmt.repairs import (
    PhoneFlow,
    async_create_fix_flow,
    replace_phone,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr, issue_registry as ir

from .test_v18 import WASHER, _ge_device, _phone, _setup, _tick, env  # noqa: F401


def test_the_new_phone_takes_the_old_ones_place() -> None:
    settings = {
        "devices": ["me", "old", "partner"],
        "escalation_devices": ["old"],
        "other": ["old"],
    }
    assert replace_phone(settings, "old", ["new"]) == {
        "devices": ["me", "new", "partner"],
        "escalation_devices": ["new"],
    }
    # Already there: not twice. Nothing picked: just gone.
    assert replace_phone(settings, "old", ["partner"]) == {
        "devices": ["me", "partner"],
        "escalation_devices": ["partner"],
    }
    assert replace_phone(settings, "old", []) == {
        "devices": ["me", "partner"],
        "escalation_devices": [],
    }
    assert replace_phone({"devices": ["me"]}, "old", ["new"]) == {}


async def _broken(hass, env, freezer):  # noqa: F811
    mobile, ge = env
    me = _phone(hass, mobile, "a", "My Phone")
    old = _phone(hass, mobile, "b", "Old Phone")  # no notify service
    new = _phone(hass, mobile, "c", "New Phone")
    async_mock_service(hass, "notify", "mobile_app_my_phone")
    async_mock_service(hass, "notify", "mobile_app_new_phone")
    washer = await _ge_device(hass, ge, "washer", "Laundry Room Washer", WASHER)
    result = await _setup(hass, washer.id, {"devices": [old.id, me.id]})
    entry = result["result"]
    await _tick(hass, freezer, timedelta(minutes=6))
    return entry, me, old, new


async def _fix(hass, issue: ir.IssueEntry, user_input: dict):
    flow = await async_create_fix_flow(hass, issue.issue_id, issue.data)
    assert isinstance(flow, PhoneFlow)
    flow.hass = hass
    form = await flow.async_step_init()
    assert form["type"] == "form"
    assert form["description_placeholders"]["phone"]
    result = await flow.async_step_init(user_input)
    assert result["type"] == "create_entry"
    await hass.async_block_till_done(wait_background_tasks=True)
    return form


async def test_pick_the_phone_from_the_repair(
    hass: HomeAssistant,
    env,  # noqa: F811
    freezer,
) -> None:
    entry, me, old, new = await _broken(hass, env, freezer)
    registry = ir.async_get(hass)
    issue = registry.async_get_issue(DOMAIN, f"phone_{entry.entry_id}_{old.id}")
    assert issue is not None
    assert issue.is_fixable
    assert issue.data == {"entry_id": entry.entry_id, "device_id": old.id}

    form = await _fix(hass, issue, {"replacement": [new.id]})
    assert form["description_placeholders"]["phone"] == "Old Phone"
    assert entry.options["devices"] == [new.id, me.id]

    # Set up again with the new phone; the next check clears the repair.
    await _tick(hass, freezer, timedelta(minutes=6))
    assert entry.runtime_data.devices == [new.id, me.id]
    assert registry.async_get_issue(DOMAIN, issue.issue_id) is None


async def test_leave_it_empty_to_stop_sending(
    hass: HomeAssistant,
    env,  # noqa: F811
    freezer,
) -> None:
    entry, me, old, _new = await _broken(hass, env, freezer)
    registry = ir.async_get(hass)
    issue = registry.async_get_issue(DOMAIN, f"phone_{entry.entry_id}_{old.id}")
    await _fix(hass, issue, {})
    assert entry.options["devices"] == [me.id]
    await _tick(hass, freezer, timedelta(minutes=6))
    assert registry.async_get_issue(DOMAIN, issue.issue_id) is None


async def test_a_deleted_phone_is_named_plainly(
    hass: HomeAssistant,
    env,  # noqa: F811
    freezer,
) -> None:
    entry, _me, old, new = await _broken(hass, env, freezer)
    dr.async_get(hass).async_remove_device(old.id)
    await _tick(hass, freezer, timedelta(minutes=31))
    registry = ir.async_get(hass)
    issue = registry.async_get_issue(DOMAIN, f"phone_{entry.entry_id}_{old.id}")
    assert issue is not None
    assert issue.translation_placeholders["phone"] == GONE_PHONE
    form = await _fix(hass, issue, {"replacement": [new.id]})
    assert form["description_placeholders"]["phone"] == GONE_PHONE
    assert entry.options["devices"][0] == new.id


async def test_the_appliance_was_deleted(
    hass: HomeAssistant,
    env,  # noqa: F811
    freezer,
) -> None:
    entry, _me, old, _new = await _broken(hass, env, freezer)
    flow = PhoneFlow(entry.entry_id, old.id)
    flow.hass = hass
    await hass.config_entries.async_remove(entry.entry_id)
    await hass.async_block_till_done()
    assert (await flow.async_step_init())["reason"] == "appliance_gone"


async def test_taking_the_phone_out_in_configure_clears_its_repair(
    hass: HomeAssistant,
    env,  # noqa: F811
    freezer,
) -> None:
    entry, me, old, _new = await _broken(hass, env, freezer)
    registry = ir.async_get(hass)
    issue_id = f"phone_{entry.entry_id}_{old.id}"
    assert registry.async_get_issue(DOMAIN, issue_id) is not None
    hass.config_entries.async_update_entry(
        entry, options={**entry.options, "devices": [me.id]}
    )
    await hass.config_entries.async_reload(entry.entry_id)
    await _tick(hass, freezer, timedelta(minutes=6))
    assert registry.async_get_issue(DOMAIN, issue_id) is None

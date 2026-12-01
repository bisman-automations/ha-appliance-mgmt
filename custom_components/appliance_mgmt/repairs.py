"""Repair flows."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.components.repairs import RepairsFlow
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import device_registry as dr, issue_registry as ir, selector

from .const import CONF_DEVICES, CONF_ESCALATION_DEVICES, DOMAIN
from .health import phone_issue, phone_name
from .migrate import ISSUE_OLD_FOLDER, OLD_DOMAIN, async_remove_old_folder

# The settings that hold phones: alerts, and who else an ignored alert goes to.
PHONE_SETTINGS = (CONF_DEVICES, CONF_ESCALATION_DEVICES)
CONF_REPLACEMENT = "replacement"


class OldFolderFlow(RepairsFlow):
    """Remove the Appliance Live Activity folder, then ask for a restart."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        return await self.async_step_confirm()

    async def async_step_confirm(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        if user_input is not None:
            await async_remove_old_folder(self.hass)
            return self.async_create_entry(data={})
        return self.async_show_form(
            step_id="confirm",
            data_schema=vol.Schema({}),
            description_placeholders={"folder": f"custom_components/{OLD_DOMAIN}"},
        )


def replace_phone(
    settings: dict[str, Any], old: str, new: list[str]
) -> dict[str, list[str]]:
    """The phone settings with ``old`` swapped for ``new`` where it was.

    The new phones take the old one's place in each list; a phone already in
    a list isn't added twice. Lists without ``old`` are left out.
    """
    changed: dict[str, list[str]] = {}
    for key in PHONE_SETTINGS:
        phones = list(settings.get(key) or [])
        if old not in phones:
            continue
        at = phones.index(old)
        kept = [p for p in phones if p != old]
        added = [p for p in new if p not in kept]
        changed[key] = kept[:at] + added + kept[at:]
    return changed


class PhoneFlow(RepairsFlow):
    """Pick the phone an appliance's alerts go to instead of one that's gone."""

    def __init__(self, entry_id: str, device_id: str) -> None:
        self._entry_id = entry_id
        self._device_id = device_id

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> FlowResult:
        entry = self.hass.config_entries.async_get_entry(self._entry_id)
        if entry is None:
            return self.async_abort(reason="appliance_gone")
        phone = phone_name(dr.async_get(self.hass).async_get(self._device_id))
        if user_input is not None:
            new = [
                d
                for d in user_input.get(CONF_REPLACEMENT) or []
                if isinstance(d, str) and d != self._device_id
            ]
            changed = replace_phone(
                {**entry.data, **entry.options}, self._device_id, new
            )
            if changed:
                self.hass.config_entries.async_update_entry(
                    entry, options={**entry.options, **changed}
                )
                # Appliance settings are read when it's set up; this also
                # checks again, which clears this repair.
                self.hass.config_entries.async_schedule_reload(entry.entry_id)
            ir.async_delete_issue(
                self.hass, DOMAIN, phone_issue(entry.entry_id, self._device_id)
            )
            return self.async_create_entry(data={})
        return self.async_show_form(
            step_id="init",
            data_schema=vol.Schema(
                {
                    vol.Optional(CONF_REPLACEMENT): selector.DeviceSelector(
                        selector.DeviceSelectorConfig(
                            filter=[
                                selector.DeviceFilterSelectorConfig(
                                    integration="mobile_app"
                                )
                            ],
                            multiple=True,
                        )
                    )
                }
            ),
            description_placeholders={"phone": phone, "appliance": entry.title},
        )


async def async_create_fix_flow(
    hass: HomeAssistant, issue_id: str, data: dict[str, Any] | None
) -> RepairsFlow:
    if issue_id == ISSUE_OLD_FOLDER:
        return OldFolderFlow()
    if issue_id.startswith("phone_") and data:
        return PhoneFlow(str(data["entry_id"]), str(data["device_id"]))
    raise ValueError(issue_id)

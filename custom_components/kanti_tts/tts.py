"""The Kanti Tiny voice as a text to speech entity."""

from io import BytesIO
from typing import Any

import kanti_tts

from homeassistant.components.tts import TextToSpeechEntity, TtsAudioType, Voice
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, NAME


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Add the voice."""
    async_add_entities([KantiEntity(entry)])


class KantiEntity(TextToSpeechEntity):
    """English speech made on this machine."""

    _attr_name = NAME
    _attr_default_language = "en-US"
    _attr_supported_languages = ["en", "en-US"]

    def __init__(self, entry: ConfigEntry) -> None:
        """Set the names."""
        self._attr_unique_id = entry.entry_id
        self._attr_device_info = DeviceInfo(
            identifiers={(DOMAIN, entry.entry_id)},
            name=NAME,
            manufacturer="Kanti AI",
            model="Kanti Tiny",
            entry_type=DeviceEntryType.SERVICE,
            configuration_url="https://kantiai.com/?utm_source=home-assistant&utm_medium=listing",
        )

    @callback
    def async_get_supported_voices(self, language: str) -> list[Voice] | None:
        """Return the one voice."""
        return [Voice("kanti-tiny", "Kanti Tiny")]

    def get_tts_audio(
        self, message: str, language: str, options: dict[str, Any]
    ) -> TtsAudioType:
        """Make a 24 kHz WAV. Home Assistant runs this in a worker thread."""
        out = BytesIO()
        try:
            kanti_tts.write_wav(out, message)
        except kanti_tts.KantiError as err:
            raise HomeAssistantError(f"Kanti could not say this text: {err}") from err
        return "wav", out.getvalue()

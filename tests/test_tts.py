"""Add the integration as a person would, then compare 50 sentences sample for sample."""

from pathlib import Path

from homeassistant.components.tts import DATA_COMPONENT
from homeassistant.config_entries import SOURCE_USER
from homeassistant.exceptions import HomeAssistantError
import pytest

HERE = Path(__file__).parent


def fnv1a(data: bytes) -> int:
    s = 2166136261
    for b in data:
        s = ((s ^ b) * 16777619) & 0xFFFFFFFF
    return s


async def test_fifty_sentences(hass):
    flow = await hass.config_entries.flow.async_init("kanti_tts", context={"source": SOURCE_USER})
    assert flow["type"] == "form"
    done = await hass.config_entries.flow.async_configure(flow["flow_id"], {})
    assert done["type"] == "create_entry"
    await hass.async_block_till_done()
    assert hass.states.get("tts.kanti_tts") is not None

    entity = hass.data[DATA_COMPONENT].get_entity("tts.kanti_tts")
    assert entity.async_get_supported_voices("en")[0].voice_id == "kanti-tiny"
    lines = (HERE / "sentences.txt").read_text(encoding="utf-8").splitlines()
    want = [tuple(map(int, x.split())) for x in (HERE / "expected.txt").read_text().splitlines()]
    assert len(lines) == len(want) == 50
    for text, (number, samples, checksum) in zip(lines, want):
        kind, wav = await entity.async_get_tts_audio(text, "en-US", {})
        assert kind == "wav" and wav[:4] == b"RIFF"
        assert (len(wav) - 44, fnv1a(wav[44:])) == (samples * 2, checksum), number

    with pytest.raises(HomeAssistantError):
        await entity.async_get_tts_audio("   ", "en-US", {})

    again = await hass.config_entries.flow.async_init("kanti_tts", context={"source": SOURCE_USER})
    assert again["type"] == "abort"
    assert await hass.config_entries.async_unload(done["result"].entry_id)

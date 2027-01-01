"""Add the integration as a person would, then compare 50 sentences sample for sample."""

from io import BytesIO
from pathlib import Path
import wave

from homeassistant.components import tts
from homeassistant.components.tts import DATA_COMPONENT
from homeassistant.config_entries import SOURCE_USER
from homeassistant.exceptions import HomeAssistantError
from homeassistant.setup import async_setup_component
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


async def say(hass, text, **options) -> int:
    """Speak the way Assist does, through the stream of Home Assistant. Gives the number of samples."""
    options[tts.ATTR_PREFERRED_FORMAT] = "wav"
    stream = tts.async_create_stream(hass, "tts.kanti_tts", language="en-US", options=options)
    stream.async_set_message(text)
    data = b"".join([chunk async for chunk in stream.async_stream_result()])
    with wave.open(BytesIO(data)) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (24000, 1, 2)
        return len(w.readframes(1 << 30)) // 2


async def test_voice_and_speed(hass):
    flow = await hass.config_entries.flow.async_init("kanti_tts", context={"source": SOURCE_USER})
    assert await async_setup_component(hass, "tts", {})
    await hass.config_entries.flow.async_configure(flow["flow_id"], {})
    await hass.async_block_till_done()
    hass.data[tts.DATA_TTS_MANAGER].use_file_cache = False  # every sentence is made, none is read from a file

    text = "Your coffee is ready."
    plain = await say(hass, text)
    # Assist sends the name of the voice that was picked in its settings.
    assert await say(hass, text, voice="kanti-tiny") == plain
    assert await say(hass, text, speed=1) == plain
    assert plain * 0.4 < await say(hass, text, speed=2) < plain * 0.7
    assert plain * 1.5 < await say(hass, text, speed="0.5") < plain * 2.5
    for wrong in ({"voice": "somebody"}, {"speed": 3}, {"speed": "fast"}, {"pitch": 2}):
        with pytest.raises(HomeAssistantError):
            await say(hass, text, **wrong)


async def test_long_text(hass):
    flow = await hass.config_entries.flow.async_init("kanti_tts", context={"source": SOURCE_USER})
    await hass.config_entries.flow.async_configure(flow["flow_id"], {})
    await hass.async_block_till_done()
    entity = hass.data[DATA_COMPONENT].get_entity("tts.kanti_tts")
    line = "The washing machine has finished and the door is still closed. "
    _, one = await entity.async_get_tts_audio(line, "en-US", {})
    _, all_lines = await entity.async_get_tts_audio(line * 30, "en-US", {})
    assert len(all_lines) > 25 * len(one)

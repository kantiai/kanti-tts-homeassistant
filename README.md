# Kanti TTS for Home Assistant

**A small English voice that speaks offline.** Text to speech (TTS) for Assist, timers, doorbells and announcements that stays in your home. No cloud, no account, no API key and no extra server.

[![Type a sentence and hear it made in your browser](https://raw.githubusercontent.com/kantiai/kanti-tts/main/assets/card.png)](https://kantiai.com/?utm_source=home-assistant&utm_medium=listing)

[Hear it at kantiai.com](https://kantiai.com/?utm_source=home-assistant&utm_medium=listing) · [All toolkits](https://github.com/kantiai/kanti-sdk) · [A voice of your own](https://kantiai.com/for-products/)

## Install

[![Open this repository in HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=kantiai&repository=kanti-tts-homeassistant&category=integration)

1. In HACS, open the menu and choose **Custom repositories**. Add `https://github.com/kantiai/kanti-tts-homeassistant` with the type **Integration**, and download **Kanti TTS**.
2. Restart Home Assistant.
3. Open **Settings > Devices & services > Add integration** and choose **Kanti TTS**. There is nothing to fill in.

Without HACS, copy `custom_components/kanti_tts` into the `custom_components` folder of your configuration and restart.

## Use it

In **Settings > Voice assistants**, open your assistant and choose **Kanti TTS** under Text-to-speech. In an automation:

```yaml
action: tts.speak
target:
  entity_id: tts.kanti_tts
data:
  media_player_entity_id: media_player.kitchen
  message: Your coffee is ready.
```

To speak slower or faster, add `options` with a `speed` from 0.5 to 2. The normal speed is 1.

```yaml
  options:
    speed: 0.8
```

Long messages are spoken to the end.

It makes 24 kHz mono WAV speech on the machine that runs Home Assistant, on Intel, AMD and 64-bit Arm, such as a Raspberry Pi 4 or 5. The voice speaks English.

If you run Home Assistant in a container and want the voice on another machine, use the [Wyoming server](https://github.com/kantiai/kanti-sdk/tree/main/languages/home-assistant).

## Licence

Apache-2.0 for the code and the voice. Keep [NOTICE](NOTICE) and [CMUDICT-LICENSE](CMUDICT-LICENSE) with it.

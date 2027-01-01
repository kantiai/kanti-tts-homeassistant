# Changelog

## 1.0.4 (1 January 2027)

The voice is now [Kanti Tiny 1.0.4](https://github.com/kantiai/kanti-tts/blob/main/CHANGELOG.md).

- **Short lines are right again.** The last version read some of them worse than the one before. `10-20kg` is "ten to twenty kilograms", a timer of `45:30` is "forty five thirty", and `the CPU's fan`, `Schedule IV`, "the sensor read 20 degrees" and "live album" sound right.
- **Counts are not fractions.** `Page 1/10` is "one of ten", and `Room 1/8` is "one eight". `5/8 inch` and `3/4in` are read as fractions.
- **Words that look like short forms.** "The answer is no. 3 tries left." keeps its "no", and "Call Max." stays a name.
- The voice has not changed. The 50 reference sentences give the same samples as before.

## 1.0.2 (1 January 2027)

- Assist speaks with Kanti again when the voice "Kanti Tiny" is picked in the settings of the assistant. Before, Home Assistant answered "Invalid options found: ['voice']".
- `speed` from 0.5 to 2, as an option of `tts.speak`. The normal speed is 1.
- Kanti Tiny 1.0.2, which reads more things the way people say them: times with seconds, ratios, network addresses, units such as Mbps, Ω and m², minus signs, and names such as Škoda and Łódź.

Thanks to langrenlibai, rxolve and gtxaspec for their reports and pull requests to Kanti Tiny.

## 1.0.1 (31 December 2026)

- First release.

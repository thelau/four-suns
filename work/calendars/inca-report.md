# Inca year strip: keeper's report (2 Nov 2026)

Output: `content/calendars/inca.json` (`system: generic`, `world: inca`, one plate, `native` row).

## Plates chosen
- **inca-atlas-seasons**: 9 of 9 panels can be dated from their labels and from canon/inca/atlas_ch5-7.md. It is the only plate that qualifies.

## Plates rejected (datable panels / total)
- inca-ward-var-weather-and-altitude (4/9): the selva heat, rescue volunteer, night warden and coastal panels show places or jobs, not dates.
- inca-ward-var-festive-sport-night (3/9): only Inti Raymi and the two Qoyllur Rit'i panels can be dated.
- inca-religion-religion-and-ritual (2/9): only the solstice and Qoyllur Rit'i panels.
- inca-rural-rural-life-and-farming (2-3/9): sowing and shearing are seasonal, but the family, Moray, Tipón, seed bank and school panels have no date.
- inca-occasions-2035-occasions (1/9), inca-everyday and every other photo-grid: 0-3 datable panels.
- inca-calendar-the-twelve-moons is `form: plate`, not a photo-grid. It is the moon board itself.

## Calendar ruling
Canon already sets the frame: "twelve moons corrected at the ushnu and sukanka pillars"; "the moon calendar anchored to the solstices is law" (timeline ruling 9); the year opens at Inti Raymi; a date is the day of the moon counted from the dark moon as day 1 (timeline ruling 13). The canon was missing the exact rules, so I filled these by judgement:
1. **Moon start.** Day 1 of a moon is the first dawn at the ushnu after sun and moon meet (the conjunction, the dark moon). Qosqo time is UTC-5. The day runs from dawn to dawn. This matches three of canon's four "about" dates (6 Jun, 5 Jul, 4 Aug). Canon's 7 May for Aymuray becomes **8 May**, because the conjunction is at 15:03 on 7 May.
2. **Solar anchor.** Inti Raymi is the moon that holds the June solstice, and Qhapaq Raymi is the moon that holds the December solstice. If a half-year would hold seven moons, the moon before the solstice moon is repeated (a second Aymuray or a second Aya Marq'ay). The Willaq Umu declares the repeat from the sunrise between the sukanka pillars. This is the best scholarly option (a lunar count checked against the solar horizon, as Bauer and Dearborn argue). The chronicles do not record how the extra moon was added. No moon is repeated between June 2034 and May 2036.
3. **Names.** The moon names are those of the atlas fact board (Guaman Poma, normalised), with "Quya Raymi" used without the "(Situwa)" suffix. The festival names follow the chroniclers (Aymoray, Situa).
4. **2035 moons** (computed with standard lunar-phase and solstice formulae; solstices 21 Jun 07:33 and 21 Dec 20:31 Qosqo time):

| Moon | Dates |
|---|---|
| Qhapaq Raymi | 11 Dec 2034 to 9 Jan |
| Kamay | 10 Jan to 7 Feb |
| Hatun Puquy | 8 Feb to 9 Mar |
| Pacha Puquy | 10 Mar to 7 Apr |
| Ayriwa | 8 Apr to 7 May |
| Aymuray | 8 May to 5 Jun |
| Inti Raymi | 6 Jun to 4 Jul |
| Chakra Qunakuy | 5 Jul to 3 Aug |
| Chakra Yapuy | 4 Aug to 1 Sep |
| Quya Raymi | 2 Sep to 1 Oct |
| Uma Raymi | 2 Oct to 30 Oct |
| Aya Marq'ay | 31 Oct to 29 Nov |
| Qhapaq Raymi | 30 Nov to 29 Dec |
| Kamay | 30 Dec to 27 Jan 2036 |

`dayBase: 1`.

## Judgement calls
- **Ayriwa start.** The conjunction (05:58 on 8 Apr) comes only 5 minutes after sunrise at sea level. The sun clears the eastern ridge at the ushnu about 15-30 minutes later, so the moon is ruled to open on **8 Apr**.
- **Season bands.** These follow the atlas and the fact board:
  - wet: Jan-Mar
  - harvest: Apr-May (April is a turning month; the harvest comes in April and May)
  - cold, ch'irau frost: Jun-Aug
  - dry, warm and sowing: Sep
  - storm, first rains: Oct
  - wet, rains and glacier melt: Nov-Dec

  Canon disagrees with itself here: the atlas gives ch'irau as May-Sep, the fact board as May-Aug. The strip uses the fact board, and September gets its own band.
- **Qoyllur Rit'i** (panel 1) is dated **6-10 Jun**, days 1-5 of the Inti Raymi moon. These are the first dark nights after the Pleiades reappear before dawn, before the solstice. The moon board also puts it in the Inti Raymi moon.
- **Pukllay** (panel 8) is dated **21 Feb**, day 14 of Hatun Puquy. The full moon is at 03:54 on 22 Feb, before dawn, so it belongs to the day that began at dawn on 21 Feb.
- **Marks:**
  - Aymoray: 21 May, the full moon of Aymuray. Canon dates only the day-credit squaring to this night; I tie the festival to the same night.
  - Situa: 3 Sep, the first crescent of Quya Raymi, after Molina.
  - Inti Raymi: 21 Jun.
  - Qhapaq Raymi: 21 Dec.
- **Panels 7-9** (January, February, May) are pinned in **2035**, because the strip covers one year. The atlas prose says the nine moments run "from June 2035 to May 2036". The seasons and moons are the same in both years. The panel labels are unaffected.

## Recommended fixes (not applied)
- `canon/inca/atlas_ch5-7.md`, chapter 6 intro: "This chapter shows nine moments from June 2035 to May 2036" → "This chapter shows nine moments of the year 2035, from the January rains to the December melt".
- `docs/canon/inca.md`, "Dates [I]": "2035 dark moons (about): 7 May (Aymuray), 6 Jun (Inti Raymi), 5 Jul (Chakra Qunakuy), 4 Aug (Chakra Yapuy)." → "2035 moons open (first dawn at the ushnu after the dark moon): 8 May (Aymuray), 6 Jun (Inti Raymi), 5 Jul (Chakra Qunakuy), 4 Aug (Chakra Yapuy); full table in content/calendars/inca.json."
- `docs/canon/inca.md`, Seasons: make ch'irau the same in both places (May-Aug cold and dry; September the warm, dry sowing month).

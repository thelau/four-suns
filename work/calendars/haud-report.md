# Year strips, Haudenosaunee (haud): keeper's report

Output: `content/calendars/haud.json` (system `generic`, world `haud`, top-level `native`).

## Plates chosen (every panel dated)
- **haud-atlas-seasons**: each label names its month; panel 7 "Late August" is pinned to 21–31 Aug 2035 (the last third of the Green Corn moon), the rest are whole months (Jan, Mar, Apr, May, Jun, Jul, Oct, Nov).
- **haud-ward-var-four-seasons-in-lake-effect-country**: 7 panels name their month (Jan, Mar, Apr, Jul, Jul, Oct, Nov). Two are dated by canon plus the plate's order (judgement calls, see below): panel 2 (winter-shuttle commuter) = February, panel 3 (ice-fishing elder) = 18 Jan–28 Feb, the lake-ice window.

## Plates rejected
- religion-and-ritual-calendar: panels 7 (the daily school Address), 8 (a Great Law recitation canon gives no date for) and 9 (a public-works opening) have no date.
- leisure-sport-music-and-objects: panels 3 (Sunday socials) and 8 (objects) have no date; 1, 2 and 7 are only "winter".
- rural-life-and-farming: 5 of 9 have no date. food: 6 of 9. occasions-2035: only panel 8 (Strawberry, June).
- calendar-the-year-at-onondaga is a code-drawn `plate`, not a photo grid.

## Calendar ruling (from canon; my additions are marked)
- Moons run from new moon to new moon. New moons are computed with the same method as `scripts/script_boards/calendar_haud.py`, in EST (standard time all year, per canon). They match canon on 9 Jan and 8 Apr 05:58.
- Canon (Dating, 1 Nov 2026): a moon takes the name of the ceremony it carries; otherwise it is "the moon after" the last one; the new-moon day is day 1 (so `dayBase: 1`).
- Midwinter = the first new moon after the solstice: 9 Jan 2035 (opens about 14 Jan). 10 Dec 2034 falls before the solstice. 29 Dec 2035 falls after it, so the **Midwinter moon of 2036 begins on 29 Dec 2035** and Midwinter 2036 opens about 3 Jan 2036.
- So the ceremonial year 2035 has **twelve** moons, not thirteen. The row is labelled "the moons", not "the thirteen moons".
- 2035 sequence: Midwinter 9 Jan · after Midwinter 8 Feb (Pleiades communities hold Midwinter here) · Maple 9 Mar · after Maple 8 Apr (canon) · Planting 7 May (canon) · Strawberry 5 Jun · after Strawberry 5 Jul · Green Corn 3 Aug · after Green Corn 1 Sep · Harvest 1 Oct · after Harvest 30 Oct · second after Harvest 29 Nov · Midwinter 29 Dec. The row opens with 10 Dec 2034 = second after Harvest (Harvest 2034 = 12 Oct 2034 moon).

## Judgement calls (canon gaps filled)
1. Several unnamed moons in a row: I counted on from the last ceremony ("second after Harvest"). Canon only gives "the moon after". The strip uses the short form "after Maple" for "the moon after Maple".
2. Green Corn moon = 3 Aug (not 1 Sep). This matches the atlas panel "Late August: Green Corn soup" and canon's "from late August". The feasts run on into the moon after Green Corn.
3. Lake ice 2035 = 18 Jan–28 Feb (canon: "about six weeks", "a cold January and February").
4. Frosts: last frost about 5 May, first frost about 15 Oct (canon: frost-free about 165 days, early May to mid-October). These are typical-year values, and the file's note says so.
5. Band edges: Dec–Feb snow, March sap run and the start of mud season, April thaw, planting from the last frost, Jun–Aug summer, Sep–Oct harvest, November first snow (canon atlas ch. 6 and the seasonal-dress rule).
6. The code-drawn year wheel draws its ceremony bars by month (Maple 3–29 Mar, Green Corn 20 Aug–30 Sep). These are ceremony seasons, not moons, so there is no conflict. No change needed.

## Label fixes recommended (optional; no label contradicts its date)
- haud-ward-var-four-seasons-in-lake-effect-country panel 2: "Winter-shuttle commuter, skis" → "Commuter, February, skis"
- same plate panel 3: "Ice-fishing elder, snowshoes" → "Ice-fishing elder, lake ice, snowshoes"

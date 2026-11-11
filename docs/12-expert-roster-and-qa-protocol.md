# Expert roster and QA protocol (25 Oct 2026, Laurent's direction)

> **Roster since 11 Nov 2026 (17 agents became 9).** The five domain QA agents (transport, built environment, material
> culture, nature, photo realism) are now six checklists inside ONE `image-qa` agent (Opus), kept word for word and run in
> order on every panel. The expert panel, continuity supervisor and urban-scale roles are held by the four
> `world-expert-<w>` agents (Opus). Unchanged: `believability-guardian`, `presentation-guardian`, `cartographer`,
> `krea-renderer`. Protocol: image-qa, then the world expert rules, then the guardians. Where the text below names a
> retired agent, read it as the matching checklist or the world expert.

Why: forensic QA (image-qa) finds generation artefacts but cannot judge whether a machine works or whether the world would
build it that way. A maglev beside its rail, or a platform with no visible track, passed QA. From now on every image is checked
by DOMAIN experts and then ruled on by the WORLD expert, who knows how that civilisation would do it in 2035.

## Roster (.claude/agents/)
| Role | Agent | Judges |
|---|---|---|
| Forensic | image-qa | anatomy, hands, faces, text, clones, seams |
| Transport | transport-systems-qa | rail, maglev, tram, gondola, ferry, road: guideway, continuity, power, platforms, passengers, interiors vs exteriors |
| Built environment | built-environment-qa | structure, spans, stairs, canals, scale, density, copy-paste towers |
| Material culture | material-culture-qa | dress, ornament, tools, instruments, food, props, wrong-world objects |
| Nature | nature-environment-qa | season, weather, light, water, vegetation, crops, animals |
| Photo realism | photo-realism-qa | documentary look vs AI look, grade and texture consistency inside a world |
| Scale | urban-scale | does the city read at its stated size |
| World experts | world-expert-mexica / -inca / -maya / -haud | adjudicate every finding: ACCEPT, REJECT, ADAPT (the in-world solution); write missing canon rules |

(New agent files load at the next Claude Code start; until then run them with a general-purpose agent told to follow the file.)

## Protocol per image or grid
1. image-qa (forensic) plus the domain experts that apply (transport for any vehicle or line; built-environment for any city
   view; material-culture for people; nature for any exterior; photo-realism for aerials and any new chapter).
2. world-expert-<world> receives all JSON and rules on each FAIL/QUESTION, correlating across domains (a transport fix must still
   fit the architecture, wardrobe, climate and economy). It writes new rules into docs/canon/<world>.md and docs/08-prompt-lessons.md.
3. Fixes are single-frame renders with the ruling's corrected scene sentence; installed; the same experts re-check.
4. Nothing goes to Laurent as 'open' if an expert can resolve it.

## Transport rules learned (25 Oct)
- A maglev or monorail rides ON a visible guideway beam, centred under or straddling the body; the guideway runs the full length
  of the train and on to a station, portal or horizon. Never beside the vehicle.
- Platforms: passengers behind the edge or on the platform, never on or in front of a moving train; the track bed is visible
  along the whole train.
- Interior window views show the guideway the vehicle actually uses.

## Added 25 Oct (late): guardians and the world timeline
| Role | Agent | Judges |
|---|---|---|
| Presentation | presentation-guardian | grid integrity, pasted-cell size and gutters, caption on the right cell, truncated labels, softness, remnants of old panels, how each card reads. Run on every grid before publishing and after any paste. |
| Believability | believability-guardian | the whole set of one world's images read together by a sceptical editor: one place, lived-in, history visible, tropes and AI tells. Run per world at the end of every round. |

Every brief to a world expert or domain expert now starts with: read docs/canon/<world>-timeline.md (real history up to the divergence, then the dated chain of invented/adapted consequences to 2035, tagged ATTESTED / INVENTED / ADAPTED) before judging. Real and invented history are one continuous past; where they conflict, the timeline's rulings win and are logged in docs/02-decisions-log.md.
Cross-world check (run each round): do the four worlds read as four different civilisations (dress, towers, palette, transport, advertising) or as one world with different ornament?

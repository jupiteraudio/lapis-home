# Changelog

## Unreleased

## 2.45.0

A faster network scan (22 Dec 2026).

- **Network scan about five times faster**: every question goes out at the same time, and web pages are read side by side. On a pretend network of 254 addresses: 10.6 s before, 1.9 s now, with the same devices found.
- Meyer GALAXY: reading stops as soon as the last answer is in.

## 2.44.2

Meyer GALAXY and d&b DS100: **Read everything** is complete, or says it is not (22 Dec 2026).

- The bridge asked for the whole tree at once and the GALAXY answers with thousands of packets; a computer that could not take them in fast enough lost some, and Lapis still said "Read 4146 values" and saved them as a backup. It now reads 100 control points at a time, asks again for what did not come back, and knows how many there should be.
- The DS100 had the same weakness: what does not come back is now asked again, by address, and counted.
- If some still do not answer, Lapis says how many, and the saved file is marked INCOMPLETE with the list of missing control points. **Check GALAXY and DS100 files saved with an earlier version: read the processor again.**
- `/v2/galaxy` and `/v2/ds100` `readall` answer with `expected` and `missing`.
- For developers: tests with packet loss (galaxybridge, ds100bridge), pa.cjs waits for the engine instead of six seconds, tools/publish-release.sh publishes only a commit whose full test run on GitHub is green, and CLAUDE.md says how to build, test and release.

## 2.44.1

d&b E12X-SUB in the library and the PA prediction; ground-stacked subs weigh what the boxes weigh (18 Dec 2026).

- Library: d&b E12X-SUB (12" bass-reflex, 45 Hz, 127 dB with D20, 358 × 530 × 448 mm, 18 kg, from dbaudio.com and the E12X-SUB manual 5.2). The heritage name E12-SUB finds it too. Library version 18, so stored libraries pick it up.
- PA: the E12X-SUB has its own profile (omni, 45 Hz lower limit), so an E-Series show predicts with its real sub.
- PA: a sub stack standing on the ground no longer gets a flying frame and 30 kg of motor cable added to its weight.

## 2.44.0
Allen & Heath SQ-5, SQ-6 and SQ-7: Lapis speaks the whole SQ MIDI Protocol (Issue 5), so the SQ does everything over the bridge that its protocol allows, like the other desks (13 Dec 2026).

- **Every SQ parameter the protocol has**: the mutes, levels, pan / balance and assignments of all 48 inputs, 12 groups, 8 FX returns, LR, 12 auxes, 4 FX sends, 3 matrices and 8 DCAs, the 8 mute groups and every send between them (4 241 values), in both NRPN fader laws (linear and audio taper). New bridge endpoint `/v2/sq`: `get`, `readall`, `set` (answers with the values before, for Undo, and what the desk reads back), `step` (±1 dB, a pan step, a toggle), `restore`, `softkey`, `scene`, `watch`, and without a desk `schema`, `paths`, `plan` (the MIDI bytes each value becomes). Changes need **Allow desk parameter changes** and a confirmation, as on X32 and WING.
- **Console tab**: an SQ is no longer a dry run. **Identify desk**, the **desk report** (strips, masters, DCAs, mute groups and a **Sends** tab with every assigned send), **Buses and groups** (input → group routing, read back), **Follow the desk** on the Live tab (the input last touched), and scenes 1 … 300 with next / previous on the Snapshots tab. New: **NRPN fader law**; **MIDI channel** says where it is on the SQ (Utility › General › MIDI). A show with an SQ starts on MIDI channel 1 (it ships on 1; a dLive on 12): a show still on the untouched default 12 moves to 1 once.
- **What the SQ cannot do over MIDI** is said where it matters: no channel or bus names, colours, preamp gain, 48V, patch, EQ, dynamics or meters. Push preview shows the names to type in on the desk and has no Read / Push for the SQ; the Gain and Input patch cards say so.
- Built from Allen & Heath's document only (docs/PROTOCOL-SOURCES.md, with the document's own inconsistencies and what to check on a desk). SQ MixPad's private link is not used. Driver status: beta, tested against the new pretend SQ (bridge/mock-sq.mjs, TCP 51335 in `npm run mock-desks`).
- Tests sq-unit.cjs (every example and table of the document) and sqbridge.cjs; zmore.cjs follows the new desk target.

PA prediction: the makers' own data for d&b Y-, A- and E-Series boxes, and measured directivity from your own measurements (15 Dec 2026).

- **Real data per model.** Y8, Y12, AL60, AL90, Y7P, Y10P, E8 and E6 now carry their published dispersion, splay range and steps, box size, weight and SPLmax (dbaudio.com, source and date per model). Before, every model without its own entry fell back to one generic profile per type (90° wide, 10° max splay, 50 kg), so a Y8 and a Y12, or an AL60 and an AL90, predicted the same.
- **A-Series as augmented arrays.** Each AL cabinet is modelled as a horn with its own 30° vertical coverage, splays 20–40° in 5° steps; auto-splay keeps every splay inside the box's range (new minimum splay).
- **Measured directivity.** A model can carry a polar table (horizontal and vertical, per 1/3 octave); the engine then uses the measured pattern instead of the fitted shape. `tools/lapis-polar.cjs` builds the table from off-axis Smaart, REW or Open Sound Meter exports; how to measure: docs/MEASURE-DIRECTIVITY.md. The makers' balloon files inside their own software are not read (their licences forbid it).
- Tests pa-polar.cjs (data per model, table interpolation, table from traces, engine with and without a table, A-Series splays).
- CI: the quick tests install the project's packages first (nopopups-unit needs acorn, which came only with a local install).
- Meyer GALAXY: reading everything waits for 1.2 s of silence instead of 0.4 s, so a busy network no longer cuts the read short.
- Tests: zdgtabs puts 48V back to allowed when it ends, and zlive19 allows it itself, so the dLive 48V test no longer fails after the DiGiCo tests (it failed on main since 2.43).

## 2.43.0
Every parameter of a DiGiCo SD or Quantum desk on the Mixer, Routing, Effects and Desk setup tabs, as DiGiCo's own iPad app reaches them; your channel strip presets now live in the Library, for every show and every desk (12 Dec 2026).

- **DiGiCo: every parameter.** All 893 External Control addresses of DiGiCo's Core2 V2 app: per input the main and alt preamp, 48V, pad, polarity, trim, mono / stereo, delay and fine delay, high- and low-pass, 4-band EQ with dynamic EQ per band, compressor (single, multiband with crossovers, de-esser), gate / ducker with key filter, inserts A and B, pan and front / back, fader, mute, solo, control group level and mute; the same on auxes, groups and matrix outputs with 8 EQ bands; aux sends (level, on, pan, pre / post), group routing, matrix sends and inputs; control groups, multis, graphic EQs (32 bands), solo masters, talkback, console name, session, counts and layout banks. Read from the desk, sent with a confirmation and read back, Undo, Follow the desk, Back up and Restore.
- **Snapshots, desk presets and macros.** The Snapshots card lists the desk's snapshots, presets and macros by name: a click recalls. Every command of the app is there too: next, previous, undo, new, insert, update, rename, renumber, move, delete; new / update / rename / lock / delete preset; fire, rename and delete macros, OSC macro buttons; save the session.
- **Safety.** Changes need "Allow desk parameter changes", recall "Allow desk snapshots", 48V "Allow 48V"; deleting a snapshot, preset or macro asks twice. Values outside the desk's range are refused with the reason, not clamped.
- **Your presets in the Library.** Channel strip presets are kept in the Library instead of one browser, so they travel with the library file and the shows folder. Library › Presets lists them with what each desk family takes (DiGiCo, WING, X32, X Air, Yamaha RCP and OSC, dLive), rename, notes, duplicate, delete, and preset packs to export and import. Presets saved before 2.43 move in once; Reset to built-in keeps them. The assistants find them with lapis_find_gear (category presets).
- **Fix**: with the bridge away, the desk parameter card (Metering, Snapshots, Console tabs) asked for the desk model again on every redraw and kept redrawing; it now shows the problem and tries again after 15 seconds.
- For developers and assistants: `/v2/digico` (schema, info, get, set, restore, readall, lists, watch); bridge/digico-model.mjs, digico-params.mjs, digico-data.mjs (generated by tools/digico-extract.mjs from tools/digico/: the app's strings and the Bitfocus table, MIT). Lapis addresses are the desk's own (`/Input_Channels/3/EQ/eq_freq_2`), times in ms (seconds on the wire). Library `presets: [{ id, kind: 'strip', name, strip, notes, updated }]`. Tests dgparams-unit, zdgtabs, zpresets.

## 2.42.0
Modular racks: DiGiCo racks are built from the cards they really hold, slot by slot, and the sockets, counts, warnings and equipment list follow (12 Dec 2026).

- **Cards on Desks & racks.** Under an SD-Rack, SD-MiNi, SD-Nano or DiGiRack, and the option slots of a D-Rack or D2-Rack, **Cards** lists the slots and what is in each: 32-Bit Mic Pre, mic/line, AES42, AES/EBU in, I/O and with SRC, ADAT, Dante, HD-SDI, 32-Bit DAC, line out, AES/EBU out, Aviom. The rack's inputs and outputs, its sockets on Inputs and Outputs and its stage-input count follow the cards. A 56 / 56 SD-Rack that holds 48 inputs and 24 outputs now has R1 In 01–48 and Out 01–24, and R1 In 49 is marked as a socket that does not exist.
- **DiGiCo's slot rules.** SD-Rack and DiGiRack: 7 input slots (input and I/O cards) then 7 output slots, an Aviom card on two output slots, input cards in one block on an Optocore loop, an I/O card's outputs on the matching output block. SD-MiNi and SD-Nano: any card in any slot, 32 and 16 at most. D-Rack 32 + 8 built in and 28 mic inputs at 96 kHz; D2-Rack 48 + 16 built in. A card list a rack cannot take is reported on Desks & racks and by the assistants' validation.
- **Digital sockets.** The Inputs tab warns when a microphone or DI is patched to an AES/EBU, ADAT, Dante or HD-SDI socket of a rack's cards, and when 48V is on one.
- **Equipment** lists the cards of every rack with its own card list (e.g. "6 × 32-Bit Mic Pre card, in RACK-01").
- **Library**: the DiGiCo racks checked against digico.biz and the data sheets. New: DQ-Rack (48 mic in, 24 line out, Dante). The SD-Nano is optical only (no MADI), as DiGiCo states; the D-Rack runs at 96 kHz too. Library version 17.
- A show without card lists is unchanged: each rack counts as the Library lists it, filled with mic cards and DACs.
- For developers and assistants: `setup.cards.rack1` = one card id per slot (show-file schema updated); `SD.CARDS`, `frameOf`, `frameSlots`, `rackCards`, `cardIO`, `portKind` in core-state-library.js; Library racks carry `frame` (`family`, `in`, `out`, `any`, `fixedIn`, `fixedOut`, `maxIn`, `maxOut`, `maxIn96`). Playbook: Console and racks. Test zcards.cjs.

## 2.41.1
Fixes from a field test of 2.40.0: a missing microphone is no longer swapped for a similar one on import, "Short boom" is a short stand, the 48V count counts every switch that is on, and a monitor mix keeps its column when its description changes (12 Dec 2026).

- **No more swapped microphones.** Inputs › Smart import (and the rider reader) matched a model name anywhere inside the text, so a KSM137 that was not in the library became an SM137, and "Beta 87" picked one of the 87A and 87C. A name now matches only from the start of a word and never runs into more digits, and two equally close models are not guessed: the channel stays empty with "mic: KSM137 (not in library)" in its notes. When the import completes a name ("MD 431" → MD 431 II), the notes keep "mic as written: MD 431". The assistants' rider reader had the same fault and is fixed too.
- **"Short boom" is a short stand.** Any "boom" counted as tall, also with "short" in front of it. The size word now decides ("Short boom", "SRB", "Kurzer Galgen" short; "Tall boom", "boom" alone tall), whatever the case and spacing.
- **48V count.** The Inputs summary (and the assistant tools) counted 48V only on channels with a model chosen. Every switch that is on now counts. Editing another field of a channel without a model (its notes, its name) also switched its 48V off without showing it: it stays on. Printed input lists show "Yes" on those channels too.
- **Monitor mixes keep their column.** A row was a mix only while its description held "Monitor", "Wedge" or "IEM": shortening "Monitor 1 - Keys" to "M1 Keys" hid the mix (its sends were kept). A row now stays a mix once it is one: when its description changes it keeps the role (stored as `mix: true` in the show file, schema updated), a row with sends in the mix grid stays a mix, and a speaker of type Monitor or IEM makes one whatever the description.
- Test zfield241.cjs (the field test's import rows, both library orders, the four renamed wedges).

## 2.41.0
No more browser popups, so an assistant can drive the whole app in a browser without getting stuck; the microphone library checked against RecordingHacks and the makers' spec sheets, 24 polar patterns corrected and 31 microphones added (12 Dec 2026).

- **Microphone library checked against its sources.** Each microphone was compared with the RecordingHacks microphone database and, where that has no page or disagrees, the maker's spec sheet; each checked entry now names its source and the check date. 13 have no page there and were not checked this time (DPA 4011, 4055, 4066, 4488, 2011; Neumann KM 140, MCM 114; Line Audio CM4; t.bone MB75; Shure KSM8; beyerdynamic TG V96; Countryman B6, E6). 24 entries had the wrong polar pattern and are corrected, among them the Shure Beta 57A and Beta 58A, Sennheiser e 906, e 609, MD 441, MKH 50 and MKH 8050 (supercardioid), Neumann KM 185, beyerdynamic M 88 and M 201, Audix D2 and D4 (hypercardioid), Sennheiser MKH 30 and MKH 8030 (figure-8), DPA 4060 and 4061 and Sanken COS-11D (omni lavaliers), DPA 4099 (supercardioid), Neumann TLM 170 R and Lewitt LCT 441 FLEX (multi-pattern) and the AKG C411 (a contact pickup, not a stand mic). The pattern sets the stage-bleed estimate on the PA tab, so these channels now get the right rejection. 68 microphones gained a sensitivity (the starting gain on Inputs uses it).
- **31 microphones added**, each with its source: Shure SM86, SM87A, SM27, KSM32, KSM44A, KSM137, KSM141; Sennheiser e 901, e 905, e 965, MD 431 II, MKH 8020; AKG C214, D12 VR, C518 M, D40; Neumann KMS 104, TLM 49; Electro-Voice RE320, ND44, ND46, ND66, RE510; Audio-Technica AT4040, ATM350, ATM450, AE6100, ATM650, AE3000, AE4100, ATM610.
- A library you edited keeps your edits: only values still equal to the old built-in ones are replaced (library version 16).

- **No more browser popups.** Every message and question that used to open the browser's own alert, confirm or prompt box (about 240, all over the app) now shows inside the page: messages as a notice in the bottom-right corner that goes away by itself (click to close it sooner), questions as a small Lapis dialog with Cancel and OK, or a text field. Browser popups froze the page until a person clicked them, and an assistant driving Lapis in a browser could neither see nor answer them, so it got stuck. Questions that send something to a desk still ask first; OK is red where the step deletes or resets something.
- For assistants and browser automation: an open question is a `<dialog data-lapis-ask>` with buttons `data-answer="ok"` and `data-answer="cancel"` (a text question also has `[data-lapis-ask-input]`); notices are `[data-lapis-note]`. `window.lapisDialogs.pending()` lists the open questions, `lapisDialogs.answer(true | false | 'text')` answers the newest one, `lapisDialogs.notes()` gives the last 50 notices. Setting `window.LAPIS_DIALOG_AUTO = (kind, text, value) => answer` before the page loads answers every question without showing it. The assistant terminal logs every notice and answer as before.
- If anything still calls the browser's alert, confirm or prompt, Lapis catches it: the text shows as a notice, a confirm answers no and a prompt answers nothing, so the page never freezes.
- For developers: `src/js/dialogs.js` (`lapisNote(text)`, `await lapisAsk(text, { ok, cancel, danger })`, `await lapisAskText(text, value)`); `SDReview.gate`, `SDBackup.importBackup` and the scene import's `take` now return promises. Test `nopopups-unit.cjs` (quick) fails on any call to the browser's popups in the app's source; `tests/dialog-shim.cjs`, preloaded into every browser case, passes the in-page dialogs to the cases' `p.on('dialog')` handlers.

## 2.40.0
Channel presets for 37 instruments (EQ, compressor from autogain, release to tempo) pushed to every desk family with a strip protocol, DiGiCo attack and release, DWG drawings straight into the venue, ADM-OSC renderers (12 Dec 2026).

- **DWG import.** PA design › *Import drawing* opens DWG files directly (AutoCAD R13 to 2018 and later), next to DXF; no converting first. It works offline and the drawing stays on your computer.
  - The import window shows a preview, the size in metres and the number of seats, and follows every choice. Layers that are off or frozen in the drawing start unticked; seats drawn more than once are ticked once; drawings far from their origin can be moved to 0, 0.
  - What cannot be drawn (curved 3D surfaces, add-on objects, missing xrefs) is said in the window.
- **The venue from the drawing, as one surface.** *Build the venue* (import window) measures the drawing's 3D floors and makes the whole walkable venue one continuous surface without gaps: stands (a plane through their rows, curved rows as curved planes), aisles, stairs, walkways, the floor and the stage, each at its real height, with shared borders. Parts are typed audience, corridor or stage; all go to ArrayCalc as listening planes. The window gives the area, the share within 10 cm of the drawing, the widest crack and the seats' accuracy before you import. On the Sport Event arena: 237 planes over 3,846 m², 99.8 % covered, seats median 1 mm; ArrayCalc 13 keeps them unchanged. Built in a worker, about 10 s for an arena.
- **ArrayCalc planes are exact.** ArrayCalc bends a plane whose front and back edges are not level and parallel. Lapis now writes every area as planes of that form (an outline of another shape becomes several that meet), curved areas as ArrayCalc's own curved planes, in full precision; before, an area was one quadrangle that held the most of it, rounded to a centimetre. The venue can be exported without loudspeakers.
- **DXF import reads more**: binary DXF, arcs in polylines, ellipses, splines, faces and meshes, arrayed and tilted blocks, dynamic blocks by their own name. Paper layouts and invisible objects stay out. Lines stacked at several heights come in once.
- **Fix**: Room › *Fit to the drawing* did not work on an imported drawing.
- For developers: `src/js/cad.js` (SDCad) and `src/js/cad-venue.js` (SDCadVenue), `src/js/cad-surface.js` (SDCadSurface), the reader derived in part from ACadSharp (MIT; its notice stays in every build). `acPlanes` and `acStore` in pa-engine.js. Tests cad-unit.cjs, cad-venue-unit.cjs and cad-surface-unit.cjs (quick), zcad.cjs.

For the engineer
- **Channel presets by instrument**: 37 instruments (from kick to cello, hand drums and percussion included), each value with its source, shown as a tooltip. EQ from four EQ cheat sheets (Sonicbids, Abletunes, Hyperbits, the ReaEQ instrument presets), read the same way every time; a **low-pass** column. **Compressor** ratio, attack and release from Sound On Sound, ProSoundWeb, Dummies and the BlueMax presets; the **threshold from autogain**: where the loudest peaks get 3 to 4 dB of gain reduction, from each channel's measured average and peak (**Thresholds from autogain**), or from the middle of the window and a typical crest factor until Listen has run. Gates follow the average too. **Release to tempo**: the song's BPM sets every compressor's release to a note value (60 000 ÷ BPM is a quarter note), the one nearest each preset's own release unless you choose one.
- **Push to more desks**: X Air / MR, Yamaha over RCP (CL, QL, TF, DM7, DM3, RIVAGE) and over OSC (DM7, DM5, RIVAGE), and the WING now from the app too; LPF on DiGiCo, WING and Yamaha; compressor attack and release on X32 / X Air, WING and DiGiCo (sent in seconds, as the DiGiCo command list gives them; every DiGiCo strip value is clamped to the list's range). Not yet checked on those desks.
- **ADM-OSC renderers** (spec v1.0) on Desks & racks › System processors: L-ISA, SPAT Revolution, d&b En-Bridge, HOLOPHONIX, TiMax and anything else that speaks ADM-OSC. Identify shows which messages the renderer answers; every object's position (polar or Cartesian, packed or per axis), width, gain, distances, mute and name, the listener and the scene change, with Send, Undo and Read everything. **Names from the input list** names object n after input channel n. **Listen 5 s** shows what a desk, QLab or a tracking system sends, each position in both forms. Tested against a pretend renderer only.

For assistants and the Bridge
- **`lapis_venue_from_drawing`** (MCP, also in the packaged bridge's tools): a DWG or DXF into the show's venue, the same way as the Import window (shared code: `src/js/cad-import.js`, used by pa.js and the tool). Preview with the numbers to check (size, seats on the planes, stage, notes, the layers and seat blocks to choose from), `apply: true` writes plan, seats, zones and the fit; then `lapis_pa` and `lapis_arraycalc` work on the drawing's planes. Playbook: PA design, step 0. Test mcp-drawing.cjs (quick). Not yet in the evaluation set.
- Bridge `/v2/strip`: items also take `lpfOn`, `lpf`, `compAtt`, `compRel`; drivers `xair`, `yrcp`, `yosc` added (`yosc` answers `noUndo: true`); settings a desk cannot take come back in `skipped`, values it would not take in `refused`. `src/js/eq-presets.js` (SDEqPresets: the presets, their sources, `thresholds(preset, {avg, peak}, window)`); autogain keeps each channel's level in `show.gainCfg.levels`. Tests eqpresets-unit (quick), stripsbridge, zstrips.
- Bridge: `/v2/admosc` (`action: schema | plan | convert | info | get | set | readall | restore | raw | listen`; `objects`, `port` (4001), `replyPort` (4002), `listenPort`). Writes need "Allow desk parameter changes", `confirm: true` and a licence; `listen` and reads are free. `bridge/admosc-model.mjs` (every message with range and default, the spec's conversion, the implementation matrix), `bridge/admosc.mjs`, pretend renderer `bridge/mock-admosc.mjs` (UDP 4001 in the test desks). Tests admosc-unit.cjs (quick), admoscbridge.cjs, zadmosc.cjs.

## 2.39.1
Licence check pinned to Polar API version 2026-10, ahead of Polar's switch to 2027-01 on 11 Jan 2027 (9 Dec 2026).

- The Bridge and the web licence check send `Polar-Version: 2026-10` (Bridge: override with `LAPIS_POLAR_VERSION`). The web check retries once without the header if the browser refuses the request, so nobody gets locked out.

## 2.39.0
Waves eMotion LV1 (beta): names, 48V, preamp gain and the desk's scene list over the LV1's own remote link; scenes over rtpMIDI as before; DiGiCo bus names and group routing from Lapis; stereo pairs on odd channels (4 Dec 2026). Beta: tested against a pretend LV1, not yet on a real desk.

For the engineer
- **Stereo input pairs start on an odd channel.** Lapis recognises a pair by its names on two neighbouring channels ("Keys L" / "Keys R", "OH Left" / "OH Right", also with a bracket after the side, or from the desk name). The Inputs tab's patch checks mark a pair whose L is on an even channel (to fix) and an L and R of one name that are not neighbours.
  - **Put stereo pairs on odd channels** moves them in one step: back into a free channel before the pair, else the pair and the channels after it move up one. Monitor mixes and monitor-desk levels move with their channels; a channel patched to its own socket follows the new number.
  - The agent tools refuse a change that puts a pair's L on an even channel (pairs already there do not block other changes) and say which channels to use. Playbook: Inputs.
  - Shared in show-schema.js (`stereoPairs`, `stereoOrder`); the Node tools load core-state-library.js and show-ops.js with it. New tests: stereo-unit.cjs (quick), zstereo.cjs.
- **DiGiCo: buses and groups from Lapis** (3 Dec). Console › *Buses and groups on the desk* reads the desk's group, aux, matrix and control group names and pushes the ones in Outputs › Buses and FX (12 characters), and routes inputs to groups. A group's new **Inputs** field takes numbers, ranges (1-10), stage positions (Drums) or input names. The routing message is not confirmed in a DiGiCo document, so every one is read back and anything the desk does not confirm is listed to route by hand. Control groups get their name only. Bus type **VCA** (VCA / DCA / control group) in the bus list.
- **LV1 remote link.** Lapis now talks to the LV1 the way Waves' MyFOH app does (OSC over TCP on the normal network port), found by the desk's own announcement. Console tab: **Read desk** and **Push** for names (16 characters), 48V (the LV1 reports it only after a change), preamp gain on the Gain card. Colours cannot be set on an LV1. Console › **Link** chooses the remote link (default) or rtpMIDI (scenes only, as in the first LV1 beta).
- **LV1 scenes over the remote link**: Snapshots › Import › *Take the list from the LV1* (names and numbers from the desk), recall, next / previous, Follow the desk. The program-change checks apply only to the rtpMIDI link.
- **LV1 scene recall and Follow the desk over rtpMIDI** (from the first LV1 beta, 27 Nov): with MIDI program change on the Snapshots tab (scene 1 = program 0), scenes up to 128.
- **Library 15**: the eMotion LV1 Classic corrected after Waves' data sheet: 16 preamps and 12 line outs on the console (it had none), 24 aux, 8 matrix, remote "rtpMIDI/UDP 5004", now with a source. New SoundGrid stage boxes (IONIC 16 / 24, DSPro StageGrid 4000, DiGiGrid IOX / IOS). Your own edits survive the update.
- **Show control**: "Waves eMotion LV1 (rtpMIDI)" in the device list.
- **Import fix**: a port label like "IO3 - 1" no longer proposes a stage box that cannot work with the chosen desk (the new IONIC 24 was offered for a dLive).

For assistants and the Bridge
- Bridge: `/v2/buses` (`action: read | write`, write needs `confirm: true` and a licence): `digico.readBuses`, `digico.writeBuses` (names, `inputs` / `clear` per group, read-back of each routing message). `buses` in the /status driver list. Tests dgbus-unit.cjs, zdgbus.cjs.
- Bridge: the `waves` driver gains `info`, `read`, `write` (names), `readPhantom` / `writePhantom`, `readGain` / `writeGain` and scenes (`list`, `recall`, `next`, `prev`, `current`) over the remote link (`bridge/lv1osc.mjs`: /zDNS discovery, framing, handshake, ping / pong). Request fields `via: "midi"` (rtpMIDI scenes, `midiCh`, `pcBase`) and `oscPort` (skip discovery). Without an announcement a recall falls back to rtpMIDI.
- `bridge/rtpmidi.mjs`: RTP-MIDI (AppleMIDI) session in plain Node: invitation on the control and data ports, clock sync every 10 s, program changes out, the desk's channel messages in.
- `bridge/osc.mjs` encodes float64 (`d`).
- Pretend desks: an LV1 remote link on tcp 47313, announced on udp 13337 (`bridge/mock-lv1osc.mjs`), next to the rtpMIDI LV1 on udp 5004 / 5005.
- Tests: lv1osc-unit.cjs (framing, discovery, the driver against the pretend LV1), waves-unit.cjs, zwaves.cjs (Console, Snapshots, both links through the Bridge).
- Protocol sources: Bitfocus Companion LV1 module (MIT), see docs/PROTOCOL-SOURCES.md.

## 2.38.0
Every parameter of the X32 / M32, WING, Yamaha DM7 / DM5 / DM3 / RIVAGE PM (OSC), d&b DS100 and Meyer GALAXY; day schedule; inputs over the network without a stage rack; WING family and rack mixers in the library (2 Dec 2026, library 14).

- **Day schedule** on the Metadata tab: the run of the show day, one row per item (time, end, what, who, where, type, notes), for a production with more than one soundcheck and show time. Paste it from a production sheet or spreadsheet (English or Dutch headers, or none: "09:30 - 10:30 <tab> Load-in"), the type is guessed from the words. Kept in time order (after midnight stays at the end), with checks: no time, end before start, two sets or soundchecks at once in one place, show details that disagree with the schedule.
  - The show details get a **Date**. The first soundcheck and show on the schedule fill the show details when they are empty (or with *Use for the show details*); printed headers take them from the schedule when the fields are empty and print the date next to the show time.
  - Printed as **Day schedule** (Print, `lapis_render` doc `day`, the crew link), and as a box on the advance sheet.
  - Show file: `show.schedule` (a list; JSON schema `scheduleRow`), checked by the validator. The agent tools write it with `schedule.+`: `"9:30"` and `"09:30 - 10:30"` are read, the type is guessed when left out; `lapis_overview` counts `schedule_rows`. Playbook section *Day schedule*.
- **A desk with a protocol and no stage rack** (an M32 with a Dante card fed from the network) now gets that protocol's channels as network inputs and outputs: as many as the link carries, capped by the desk's option card (M32 + Dante: 32 in, 32 out). They come first in the default patch (`Card In 01…`), ahead of the local inputs, the way a rack would. Before, only the local inputs were counted. Same for the FOH desk and for a monitor desk on an analog split.
- Not for per-port links (AES50): an empty slot there still means a rack is yet to be chosen.
- **Card / network inputs and outputs** (Desks & racks): empty means automatic (the field shows the count, "32 (auto)"); type a number to set it, 0 for none.
- **Midas M32 / Behringer X32: the 8 aux return channels take inputs too** (library field `auxCh`, library v12): 32 + 8 = 40 inputs. Inputs 33–40 land on the aux returns, with a note to route them there on the desk (no gate or compressor on an aux return). A stored library gets the field when Lapis opens it.
- **X32 / M32: every parameter of the desk.** The full protocol (Unofficial X32/M32 OSC Remote Protocol 4.02, its 0.64 edition and the Behringer table) is now one model in the bridge: 4 135 nodes, 15 036 values, all 61 effects with their parameters, 17 meter pages, scenes, cues, snippets, presets, preferences, status and actions.
  - **New Desk tabs: Mixer** (channels, aux inputs, FX returns, buses, matrices, main LR / mono, DCAs, mute groups, automix), **Routing** (input / output blocks, user routing, outputs, head amps, iQ speakers, insert slots, DP48), **Effects** (the eight slots with named parameters for the loaded effect), **Desk setup** (links, mono / LCR, preferences, keys, solo / monitor, talkback, oscillator, user assign) and **Recorder** (USB recorder / player, X-Live! card, with the USB file and session lists).
  - **X32 / M32 cards** on Snapshots (show, cues, scenes, snippets with load, save, rename, copy, delete; preset libraries), Metering (any meter page or the RTA, as bars), Network (IP, card, AES50), Show control (remote / MIDI) and Console (identify with a firmware check, back up every parameter, restore a backup or an X32 scene file, save as a scene file, read a node, send a node line, status, screen and actions).
  - The tabs follow the desk chosen on Desks & racks (FOH, or the monitor desk on the Console tab); without an X32 / M32 they point there. Values are read when a section opens; *Follow the desk* shows changes made on the desk as they happen.
  - Changes wait as pending values until **Send**; the bridge needs the new **Allow desk parameter changes** switch (off by default) and a confirmation, and answers with the old values (**Undo last send**). Resets, formats, network and clock changes ask twice. Writes need a licence; reading stays free.
  - Bridge: `/v2/x32` (schema, parse, format without a desk; info, get, plan, set, node, nodeset, readall, restore, showdump, scenes, dataset, libs, usb, xlive, meters, subscribe, watch). The pretend X32 answers the whole model. New tests: x32bridge.cjs, zx32.cjs.
- **WING, WING Compact, WING Rack: every parameter of the desk.** *WING Remote Protocols* 3.1 (P.-G. Maillot) is now one model in the bridge (bridge/wing-model.mjs, generated by tools/wing-extract.py): 5 767 nodes, 31 374 values and the 119 effect, plugin, filter, gate, dynamics and EQ models with their parameters.
  - The Mixer, Routing, Effects, Desk setup and Recorder tabs and the Snapshots, Metering, Network, Show control and Console cards now serve the WING too. A block shows the parameters of the model loaded in it and reads the new ones when the model changes.
  - WING cards: the open show's scenes (Go, Next, Previous); meters over the native interface (TCP 2222); identify with a firmware check; back up and restore (also WING snapfiles); save as a snapfile; node children, values and descriptions; node text lines with the desk's OK or error; the desk's own parameter list; W-Live SD sessions and the USB player.
  - Bridge: `/v2/wing` (schema, parse, format, midi without a desk; info, discover, get, plan, set, node, nodeset, readall, restore, scenes, wlive, usb, defs, nativeget, meters, watch), with the same switch, confirmation, second confirmation and Undo values as the X32. `midi` gives the bytes for scene and tag recall, GO / NEXT / PREV, CCs and SysEx.
  - The colour map between Lapis and the WING follows the document's colour chart (it was off before). The desk report adds the WING's identity and every value of the strips.
  - The pretend WING answers the whole model over OSC, discovery and the native interface. New tests: wing-unit.cjs (the document's own examples), wingbridge.cjs, zwing.cjs.
- **Yamaha DM7, DM5, DM3, RIVAGE PM: every parameter of Yamaha's OSC specifications.** The DM Series V2.0.0, DM3 Series V1.0.0 and RIVAGE PM Series V1.0.2 parameter lists (197, 123 and 231 rows) and their value tables are one model in the bridge (bridge/yamaha-model.mjs, generated by tools/yamaha-extract.py), sized per model: 20 000 values on a DM5 Compact, 57 000 on a DM7, 203 000 on a DSP-RX-EX.
  - The Mixer, Routing and Desk setup tabs serve these desks too (with an OSC or RCP connection on the Console tab). The protocol only sets: the tabs show what Lapis sent, and Undo goes back to what it sent before.
  - Snapshots card: recall by number (DM lists A and B, Next, Previous), ask the current scene. Console card: the specification, save and resend what was sent.
  - Bridge: `/v2/yamaha` (schema and plan without a desk; set, restore, get / readall of what was sent, scene, forget); `/v2/scenes` recalls on the OSC driver too. Names, colours and A/B select use each document's own address form (DM3 and RIVAGE add the fixed second index) and colour names (RIVAGE: White, LtGreen, OFF).
  - The pretend DM7 checks every message against the document (and can be a RIVAGE). New tests: yamaha-unit.cjs (the documents' own examples), yamahabridge.cjs, zyamosc.cjs.
- **d&b DS100 / DS100M: every parameter of d&b's OSC document (1.3.12).** A new System processors card on Desks & racks: identify, every parameter by section and channel (edit, Send, Undo), read everything, scenes (previous, next, recall major.minor, name and comment), meters, any address with patterns, device clear behind two confirmations. Sized to the licence the device reports (64 × 24, 64 × 64, 128 × 64).
  - Bridge: `/v2/ds100` (schema and plan without a device; info, get, set, readall, restore, scene, meters, raw, clear), bridge/ds100-model.mjs and ds100.mjs; a pretend DS100 with OSC patterns. New tests: ds100-unit.cjs (every example of the document), ds100bridge.cjs, zds100.cjs.
- **Meyer Galileo GALAXY 408, 816, 816-AES, Bluehorn 816: every control point of the GALAXY Programming Guide (Rev B4)** on the System processors card: 494 control points widened to 7 455 on an 816 (5 587 on a 408), read and sent over OSC; ranges, defaults and units from the device over its ASCII server; follow the device (subscriptions kept alive); snapshots (list, recall with exclusions, update, create, delete); meters; regular expressions; ASCII lines; ping.
  - Bridge: `/v2/galaxy` (schema, plan, ports without a device; info, get, set, readall, restore, describe, snapshots, snapshot, ping, meters, raw, ascii, watch), bridge/galaxy-model.mjs (generated by tools/galaxy-extract.py) and galaxy.mjs; the OSC encoder now writes T / F and 64-bit integers; big pattern reads use an 8 MB receive buffer (DS100 too). A pretend GALAXY 816 (OSC and ASCII). New tests: galaxy-unit.cjs (every byte example of the guide), galaxybridge.cjs, zgalaxy.cjs.
- The capacity cards name the network channels; `lapis_overview` gives `network_inputs` / `network_outputs`, and the monitor desk's `inputs`, `local_inputs`, `network_inputs`, `outputs`.
- **WING** now lists its option cards and modules: WING-LIVE (stock), WING-DANTE and WING-MADI in the slot, AOIP-DANTE or AOIP-WSG inside. Dante and MADI are protocols of the desk; local I/O is 16 in / 16 out (8 mic + 8 aux TRS each way).
- **New: WING Compact and WING Rack** as their own models (24 mic in, 8 XLR out; the Rack's 4 rear TRS outs copy the XLRs). Values from the WING-series user manual (20 Oct 2025).
- **New: X32 Rack** (16 mic in, 8 XLR out, 6 aux in/out, X-USB card).
- **M32C** has a source and its card options, and is now verified.
- **X32 Rack** takes the 8 aux return channels as inputs too (`auxCh`, like the X32 and M32).
- Your own edits to WING, M32C and the X32 / M32 aux channels survive the update (library-diff.json, versions 13 and 14).

## 2.37.0
ArrayCalc export in one click (26 Nov 2026).

- **PA › ArrayCalc / R1 › Export ArrayCalc project…** no longer asks for files when the shows folder holds "ArrayCalc template.dbpr" (and "ArrayCalc donors/"): it writes the project straight away and saves it in the shows folder's **ArrayCalc** folder (a new name, never over a project you saved in ArrayCalc), with *Download a copy* if you want one. *Use other projects…* still lets you choose files.
- Projects you choose once are kept in the shows folder for next time (*Keep them in the shows folder*, on by default).
- Bridge: `/v2/arraycalc` takes `{ check: true }` (is a template there?), `remember` with an uploaded template, and returns `saved` and `kept`.

## 2.36.0
Free documentation, the rest with a key (25 Nov 2026).

- **The public build (lapis.jupiteraudio.org/app and the app the release Bridge serves)** keeps the documentation free for everyone, with every export: Rider, Metadata, Tour, Inputs, Outputs, Equipment, Diagram and Library. Desks & racks, PA design, Metering, Network, Power, RF, Console, Live, Snapshots and Show control show a licence wall (🔒 on their buttons) until a key is entered.
- **Unlock by pasting the key** (wall or Metadata › Licence). The browser checks it with Polar, sending only the key and our organisation id, at entry and once a week; offline is fine for 45 days. A Bridge on the same computer with a valid licence unlocks the app too. The free Non-commercial key unlocks everything. Same version rule as the Bridge: one-time keys cover up to the next major; a stopped monthly key locks again.
- Development builds and licensed (stamped) copies are never locked. New test: zlicweb.cjs.
- Content-Security-Policy: connect-src adds https://api.polar.sh.

## 2.35.0
Licences: pay once or monthly (25 Nov 2026).

- **One-time licences, like Reaper:** a key bought while version N is current covers every version up to N+1.99 and never expires (bought during 2.x: up to 3.99). A newer major shows "This licence covers Lapis up to version 3.99" and blocks sending until upgraded; older versions keep working. Release dates of new majors go in `MAJOR_RELEASES` (bridge/licence.mjs).
- **Monthly subscriptions** (keys `LAPIS-M…`, `LAPIS-CO-M…`): every version while the subscription runs; when it stops, Polar revokes the key and the Bridge goes back to free mode (reading only).
- The yearly-subscription logic (revoked key = licence year ended, old versions keep working) is gone: no yearly subscriptions were sold.
- Bridge panel shows "free updates up to 3.99" for one-time keys. Prices now include VAT: one-time €69 / €189 / €590 / €1,490, monthly €5 / €14 / €39 / €99. COMMERCIAL.md, the licence draft and the site's licence page updated.

## 2.34.0
PA design: coverage down to 40 Hz.

For the engineer
- **31.5 Hz and 63 Hz bands** on the coverage map and the section view (31.5 Hz covers about 22–45 Hz), so sub arrays, steering and the left/right power alley can be checked where they matter.
- **Subwoofer low limit:** subs roll off below the data sheet's −5 dB point (KSL-SUB 36 Hz; generic subs 35 Hz), editable per model as `lowHz`.
- **Section views: export resolution of their own** (PA design › Sections › Export): Standard by default, about 75 dpi on the page and quick; High, about 150 dpi and about four times as long. Whatever the screen is set to; before, the print used about 3,500 cells. Stored in the show as `pa.section.exportRes`.
- **Decorrelated sources:** a hang's `decorr` tag (for example L and R subs with their own all-pass / EQ) makes tagged sides add in energy instead of coherently (Hill, AES 2017 §3.3).
- **Steered sub columns:** `steer_ms` (per-cabinet delay, top to bottom) goes into the ArrayCalc export per cabinet.
- **Cardioid subs without a measurement** stay flat below their design frequency, as the maker's processing keeps them; before, the modelled pair fell 6 dB per octave there. Results at 125 Hz move by up to about 1 dB.

For assistants and the Bridge
- `lapis_pa` takes `band` 31.5 and 63.

## 2.33.0
Metering: Smaart, the resonance analyser and the prediction check.

For the engineer
- **Metering tab** (Infrastructure): connect Smaart (state, open measurements, reset averages, delay tracking, generator), add exported traces (Smaart, REW, Open Sound Meter), place microphone positions on the PA plan.
- **Prediction check:** a measurement against the PA design's prediction at its microphone position, per third-octave band, with tilt and hints; arrival times against Smaart's delay finder, with the system latency taken out over several positions.
- **Room modes** moved from PA design › Venue to the Metering tab, next to the resonance analyser that uses them. Everything about measuring and resonances now lives on Metering.
- **Resonance analyser:** narrow peaks with Q, ring time and the room mode they match, common to several positions or local, a cut to try; comb-filter peaks and dips get no EQ.

For assistants and the Bridge
- Bridge: Smaart request `measurements` (the open measurements, read-only).

## 2.32.1
Tell us what you find, and an easier Mac download.

For the engineer
- **Send feedback** (Show tab, and in *Report a problem*): opens a short form for bugs, ideas, questions and field-test results. No account needed; attach the saved report file there.

On the site
- **Feedback** page (/feedback): forwards to the current feedback form.
- **Mac download**: the Bridge now comes as *Lapis Bridge.app* in a zip. Double-click to start; no Terminal commands. (The bare program file opened as a text document when downloaded with a browser.)

## 2.32.0
Keep shows safe, and tell us what broke (roadmap: trust to install, a way for testers to talk back).

For the engineer
- **Save all shows** (Show tab, and the Shows list): one backup file with every show in this browser. *Open show file* reads it back and adds only the shows that are not here yet.
- **Backup reminder**: when a show has changes in no file for more than a week, a banner says so, once a week. The Shows list says how many shows are in no file yet.
- **Report a problem** (Show tab): a short text file with the version, the browser, the tab, the bridge and licence state and the last errors. The open show only goes in if you tick it. Nothing is sent: you save the file and send it.

On the site
- **Test Lapis** page (/testers): what to try, how to report, field tests on real gear.

## 2.31.0
Licences, and a protected public build.

For the engineer
- **Licence key** (Bridge panel › Licence): paste the key from your receipt. Reading from desks and devices is always free; sending changes to them needs a key. Non-commercial users get a free key. The Bridge checks the key once a month and sends only the key, never your shows or anything about your computer; up to 45 days offline is fine. After a licence year ends, the versions you received keep working.

For Jupiter Audio
- **Selling through Polar**: Solo, reduced €69 · Solo €189 · Small company €590 · Company €1,490 per year (excl. VAT), and a free Non-commercial key. Keys: Solo 2 computers, company tiers 5, Non-commercial 2. To block a key (refund, abuse), disable it in Polar; a revoked key (subscription ended) counts as an ended licence year.
- **Protected build** (`tools/build-protected.mjs`): minified scripts and a hidden licence tag; `tools/trace-copy.mjs` finds which licence a leaked copy came from. `LAPIS_RELEASE=1 node tools/bundle-bridge.mjs` builds the customer Bridge: protected app inside, licence check on, minified.
- Licence wording updated (COMMERCIAL.md, site, licence draft): the monthly key check replaces "no activation".

## 2.30.1
- **Readable source**: every source file (src/js, bridge, tools) formatted with Prettier (print width 140, settings in `.prettierrc.json`); no change in what the app does. Run `npx prettier --write "src/js/*.js" "bridge/*.mjs" "tools/*.cjs" "tools/*.mjs"` before a commit to keep it so.

## 2.30.0
LiveProfessor sessions from the input list, and your plugins in the library.

For the engineer
- **Build a LiveProfessor session** (Desks & racks › LiveProfessor › *Build session…*): one chain per input channel, each on its own insert, chosen by source from the chains of an earlier show (or chain files) and copied with their plugin settings. Stereo pairs become one stereo chain where your chain is stereo; spare and unknown channels pass straight through; groups and the master go on the insert channels you give them. The template is one of your own projects, so your interface, buffer and OSC ports stay. Nothing leaves the browser.
- **Library › Plugins**: the plugins on your computers (maker, formats, runs natively, computer). *Scan this computer* reads the plugin folders through the bridge (names only); the session builder names the plugins your chains need that are not on the list.

For assistants
- `lapis_find_gear` with category `plugins` searches the plugin list (only when asked for).
- CLI: `lapis-cli lp-chains PROJECT.rack2 [--out FOLDER]` (a chain library from a project) and `lapis-cli lp SHOW --template T.rack2 --chains FOLDER|P.rack2 [--out X.rack2]` (preview without --out).

Under the bonnet
- `src/js/lp-session.js` (`SDLPSession`): LiveProfessor's project format (JUCE ValueTree, binary) read and written byte for byte, chain library, source families, plan and build. The format was learned from the user's own projects; docs/PROTOCOL-SOURCES.md says how far it is checked (a built project has not been opened in LiveProfessor yet).
- Bridge: `/v2/plugins` (read-only plugin folder scan, `bridge/plugins.mjs`).

## 2.29.1
- **Smaart**: the bridge's `/v2/smaart` link is checked on a real Smaart (LE 9.6.4 on macOS, 19 Nov): reading the state, the generator level, resetting averages and delay tracking work. Not yet tried on a real Smaart: switching the generator on, and the password login. docs/PROTOCOL-SOURCES.md has the details.
- **Stand-alone bridge (the download)**: 2.29.0 was packaged without its Smaart code, so a Smaart call failed there (and could stop the bridge). The Smaart link is in now, and the packaging refuses to build when a bridge file is left out.
- Tests run on Windows: ES modules are loaded by file URL, the build writes LF only (so the script hashes match on a Windows checkout), and the remote test skips its shell-script cloudflared stand-in there.

## 2.29.0
System design after Bob McCarthy, *Sound Systems: Design and Optimization* (3rd ed.), read in full and checked against the engine; Lake in the library; a first link to Smaart.

For the engineer
- **Auto-splay aims at the right heads.** The top box aims at the ears seen at the highest angle and the bottom box at the lowest (McCarthy's VTOP and VBOT), no longer at the last and the first row. Under a balcony the last row is under the balcony, so 2.28 aimed the top box below the balcony: in a test hall the balcony sat 13 dB down; now it is within 1 dB of the stalls.
- **Box count after McCarthy 11.4.3**: splay ratio = 1 / range ratio (the 1.5 : 1 limit between neighbours was Lapis's own and is gone); quantity × average splay = coverage gives the count for an even level from the last row to the first (`boxes_for_even_coverage`, offered as a ready change), apart from the count that just reaches the first row. Each array reports its range ratio and the drive sections it needs (at least the range ratio, rounded up).
- **A single box** is aimed by McCarthy 11.3.3–11.3.4 (coverage = spread × range ratio; the aim moves toward the far seats as the range ratio rises, and reaches them at 2 : 1); above 2 : 1 it says to use an array or a fill. A box given its own zones is checked horizontally by forward aspect ratio (11.3.1).
- **New checks in the PA report**: summation zones per seat at 1 kHz (coupling, combing, transition, isolation, 4.2.1); under-balcony delays by clearance × return ratio (11.7.2); a fill that runs out of headroom before its main (11.2.2); how far a crossover's timing drifts with 10 °C (14.9.3).
- **Hearing**: the Dutch convenant's limits for audiences up to 13 (91 dB(A)) and 14–15 years (96 dB(A)).
- **Library**: Lab.gruppen Lake LM 44 and LM 26 (interfaces, with I/O and sources), PLM 12K44 (amps). Library version 11: they appear in your own library on the next start.
- **Stage mics: bleed and noise floor** (PA tab card, `stage_mics` in `lapis_pa`): per mic channel, the loudest other source at the mic, the PA spill at the show level, how clean the channel is, and the noise floor at the starting gain. An estimate from the input list.
- **Mirror** links the copy: moving, turning or changing one hang changes its mirror image (untick *Linked* to free it).
- **Sections**: Normal, Fine (default) and Finest resolution.
- **Equipment list**: a flying frame per flown hang straight from the PA design; subs on the floor get no frame and no motor.
- **Live meters** on the channel tiles: a dBFS meter law with room for the headroom (−20 dBFS at half height), marks at −18 and −6 dBFS, a 3-second clip cap.
- **X32 / M32 push**: a named channel no instrument family matches goes White instead of Off (black); laptops, backing tracks and samplers go Cyan, panel and host mics White.
- **Smaart** (bridge): `/v2/smaart` reads Smaart's state over its API (v4, WebSocket), resets averages, switches delay tracking and sets the generator level; the generator only goes on with an explicit confirmation; read-only mode blocks every change.

Docs
- `docs/SCIENCE.md`: a section with McCarthy's rules and which ones the engine applies; citations corrected (sub alignment: Procedures 14.9 and 14.14); the newer standards (IEC 60268-16:2020, ISO 226:2023) listed as not yet in the engine.

## 2.28.0
The Mac copy and GitHub had drifted apart at 2.26: this release joins them (Chataigne export and its tool from the Mac, live co-working and 2.27.1 from GitHub), and fixes what a fresh review of Lapis found.

For the engineer
- **Stage plot** (Inputs › Stage plot, document `stage`): a plan of the stage drawn from the stage positions. One block per position with its channels; wedges and in-ear mixes stand at the position named in their use; FOH sits in front of the audience line. Positions get a first place from their name and are dragged (or moved with the arrow keys) to where they stand. Prints, and is part of the share file.
- **RF**: new frequencies keep microphones and in-ear transmitters apart: microphones from the bottom of the range, in-ears from the top, at least 4 MHz between the groups, and 100 kHz inside the edges of the licence-free ranges, where the ranges allow. The plan says how close the groups ended up.
- **PA, subs to tops**: one figure leads, the delay by path. The model's own best delay and polarity are shown apart, labelled as an estimate (they used to be given as the advice).
- **Loudness rules** beside the Dutch ones: Germany (DIN 15905-5, 99 dB(A) over 30 min), Switzerland (V-NISSG, 100 and 96 dB(A) hourly), France (décret 2017-1244, 102 dB(A) and 118 dB(C) over 15 min, both checked), Flanders (VLAREM, 100 dB(A) over 60 min and 95 over 15). Sources in docs/SCIENCE.md.
- **Review**: a value an assistant set shows where it came from (the rider line) when the assistant said so; stand-ins and values it was not sure of come first. A stand-in whose real model has since entered the library is flagged.

For assistants (the 16 tools, the CLI and LapisAPI in the browser)
- Every fault of a call comes back in one answer (a bad path no longer hides a bad value); an unknown part lists every part that can be written.
- Listings say when they are cut: 70 channels read as 70, not as the first 40.
- Physical ranges: a trim of −5 m, 200 °C or 140 % humidity is refused with the valid range (only when the call introduces it: old shows still open and change). A list row cannot be made by number beyond the end.
- The nearest library names in an error are named as what they are: names, not substitutes.
- `why` on a change or an input row (`source`, `sure`, `standin_for`) is kept with the review flag and shown to the person. `lapis_overview` lists what was asked for and not given (`gear_asked_for`).
- `rev` on every answer about a show and `if_rev` on a write: a write planned on an older revision is refused instead of writing over the person's change.
- `lapis_pa`: `proposals` (ready changes for what the advice says) and `try` (work changes through without writing them); a hang gives its aim both as `az_deg` and as a bearing.
- `lapis_render` `format: "png"`: a picture of each document, for an assistant that can look at what it made.
- `lapis_guide` topics `example` (a small complete show to copy shapes from) and `schema`, for clients that see tools and not resources.
- LapisAPI wrote assigned frequencies under a path that does not exist (`.mhz`); the review flag now names `.freq`.

Under the bonnet
- **Content-Security-Policy**: the page runs only its own scripts, each named by its hash, and no eval. Text from a rider, an imported list or a show file cannot run as script even where an escape was missed. The bridge names its pairing line by hash; the print tool takes the tag out of its local copy.
- **Quick tests on every push** (`npm run test:fast`, .github/workflows/test.yml): the pure cases and a syntax check of every source file, about twenty seconds, no browser.

Earlier, unreleased until now
- **Chataigne export for assistants and scripts**: the MCP tool `lapis_chataigne` (preview, then `apply`; now 16 tools) and `lapis-cli chataigne FILE [--out X.noisette]` write the same Chataigne project as the Snapshots tab button. Nothing is replaced unless `overwrite` is given.
- **Chataigne export**: Snapshots › *Export Chataigne* writes a Chataigne project (`.noisette`) with one action per scene in one state: the scene's
  QLab cue (Start) and the MIDI it sends (desk bank and program change, program-change targets, control changes, note on). Open it in Chataigne, choose the
  MIDI port in its MIDI module, and bind each action to a button, timecode or whatever starts your scenes.  The file layout was learned by saving projects in Chataigne 1.10.5b13 and loading generated ones; no Chataigne code is used.
- New pure module `show-triggers.js` (`SDShowTriggers`): the MIDI a scene sends (`messages`), the scene plan (`plan`) and the Chataigne writer
  (`chataigne`). The Snapshots tab and *Make QLab cues* now take their MIDI from the same function.
- Library sources: the Behringer X32 and X32 Compact, Midas M32 and DL32 now record the maker's product page and the date it was read (`src`, `checked`). Verified entries without a source: mixers 22 to 19, racks 20 to 19.

## 2.27.1
- Assistants build a show in the order of Lapis's tabs (Metadata, Desks & racks, PA / Network / RF, Inputs, Outputs): the playbook,
  the in-page guide and the checks say so. Input channels in a show without a console now give a warning (the Inputs tab shows
  them only once a console and its racks are set), so an assistant asks which console first.
- A change an assistant applies in the browser marks the show as changed (its time), so the show list in other tabs follows.

## 2.27.0
- **Work on a show together, live**: Lapis tabs in one browser now share the open show. What one tab saves appears in the others
  within a second; a change you have not saved yet is kept when another arrives (merged value by value; where both changed the same
  value, yours wins); while you type in a field the update waits until you leave it. The list of shows follows too.
- **LapisAPI** in the page: the same operations as the MCP tools (overview, get, set, setInputs, checks, findGear, review, pa, rfPlan,
  shows, open) for an assistant working in a tab of your browser (Claude in Chrome). Previews unless `{ apply: true }`; what it applies
  is saved, shows in your tab at once ("Changed by the assistant") and waits in the review bar like any assistant-made value. It never
  reaches the bridge or a desk. Works on the website, the bridge's page and the file alike.

## 2.26.0
- **ChatGPT and other web assistants**: Bridge panel › *ChatGPT and other web assistants* puts the design-time tools on a secret web address
  through a tunnel (the bridge starts a cloudflared quick tunnel when cloudflared is installed; no account): an MCP server over Streamable
  HTTP for ChatGPT's developer mode, and an OpenAPI description for a custom GPT's Actions. Same 15 tools as for Claude, in the shows
  folder; values stay flagged for your review; never the desk. Through the tunnel nothing else of the bridge answers. Off by default;
  *New secret address* retires the old one; `lapis-bridge --remote` for headless use. Steps in `docs/AI-CLIENTS.md`.
- The bridge stops its tunnel when it is stopped (Ctrl-C, closing the window).

## 2.25.0
- **ArrayCalc project export (.dbpr)**: PA › ArrayCalc / R1 › *Export ArrayCalc project…* writes the PA design as a d&b ArrayCalc 12 project to open,
  check and save in ArrayCalc: line arrays and flown sub columns (frame at the pick height, every box's angle and splay, the hinge chain as
  ArrayCalc keeps it, the aim, pick loads and the single pick hole from Lapis's balance), point sources, ground SUB arrays, amplifiers with
  their settings and Remote IDs one after the other, absolute delays, and the audience zones as listening planes. It starts from an ArrayCalc
  project of your own (the template) and takes every cabinet, frame and amplifier from a project of yours that already holds the model, so
  nothing is written from scratch; a model no project holds is listed, not guessed. Needs the bridge. For assistants: `lapis_arraycalc`
  (preview, then `apply`), with the template found as `ArrayCalc template.dbpr` and donors in `ArrayCalc donors/` in the shows folder; for
  scripts: `lapis-cli arraycalc`. Checked against the ArrayCalc project the user built by hand from the build sheet: every box within 2.4 cm,
  the same picks, 71 amplifiers, Remote IDs and unused channels, and it reads back through the importer into the same design.
- The ArrayCalc frame and the plane-from-zone rule now live in the PA engine (`SDPAEngine.acFrame`, `quadOf`), shared by the build sheet,
  the export and the import; `SDShowEngines.arraycalc` gives the design in ArrayCalc's terms.
- **Gear library 10**: Yamahiko piano contact pickups CPS-PF1S (live) and CPS-PF1R (recording), with mounting and the note that they need a
  high-impedance DI; "Yamahiko" on a rider finds the CPS-PF1S.

## 2.24.0
- **Review before a push names the values**: Lapis asks only when an assistant-made value that nobody has reviewed touches what is about
  to go to the desk (the channels sent; for a patch also the console and racks), and the question lists those values in plain words.
  Sending channels with nothing unreviewed goes straight through.
- **The in-app assistant runs the PA and RF engines**: `pa_report` (the PA tab's design: splays, coverage, STI, levels, alignment, rigging,
  advice) and `rf_plan` (checks the wireless plan; with your OK fills the missing frequencies, with Undo).
- **Fills and delays for assistants**: `lapis_pa` lists where hangs meet (`crossovers`), how far apart they arrive there and, for a fill that
  arrives before its main, the delay to try, once per fill (McCarthy ch. 14). `docs/SCIENCE.md` says how.
- **Gear library 9**: DiGiCo Quantum 326 (not yet verified), Shure Beta 181 and Beta 98AMP, beyerdynamic M 160 (passive ribbon: no 48V),
  Rupert Neve Designs RNDI, DPA 2015 and d:facto 4018VL, Sennheiser MKH 8060, Audix SCX25A, each with its source and date. Quantum 5 no longer
  lists Waves as a stage-rack protocol (it has the separate Waves field like the other Quantum desks).

## 2.23.0
- **The AI tools over HTTP**: the running Lapis Bridge answers `POST /v2/tools/<name>` with the same tools as the MCP server, for assistants that
  cannot start one. `GET /v2/openapi.json` describes them (OpenAPI 3.1), `GET /v2/tools` lists them. Pairing code in `X-Lapis-Key`; works in the
  shows folder chosen in the app; each call runs in its own short process, so a render never holds up the desk link.
- **Where the numbers come from**: `docs/SCIENCE.md` lists every method (PA, alignment, rigging, levels, wireless, capacity rules) with its source
  and whether it is checked against that source, follows it, or is an estimate. Assistants read it with `lapis_guide`, topic `science`.
- PA for assistants: the sub-to-top alignment now also gives the delay **by path** (arrival times of the nearest top and sub at mid-depth of the
  audience, d&b TI 385 / McCarthy 14.9) and says that the model's own best delay and polarity are an estimate.
- RF › Coordination rules: region **Own ranges** for a country other than the Netherlands or for a licence: type the ranges you may use
  ("470-694, 823-832") and the checks, Suggest and the print follow them. `lapis_rf_plan` takes the same as `ranges`.
- Gear library: `node tools/lapis-libcheck.cjs` checks the rules a contribution must keep and reports how many entries carry a source.
  `CONTRIBUTING.md` says how to add gear, a calculation or a driver so that it stays checkable.
- Show files: a place for file-format migrations (`SDShowSchema.migrate`), used wherever a file is opened. Format 1 is still the only one.
- Evaluation: first run through a real MCP client (Claude desktop app), `eval/RESULTS.md`.

## 2.22.0
- **The AI tools are in the Lapis Bridge download**: `lapis-bridge --mcp --root <shows folder>` is the MCP server (no Node.js, no repository); it
  works in the app's shows folder when `--root` is left out. Documents are now drawn by the Chrome, Edge or Brave on the computer from the
  command line (`tools/lapis-print.cjs`): Playwright is no longer needed to render, only for the tests. Same pages, pixel for pixel.
- **Ground sub arrays for agents**: `lapis_sub_array` (gradient pair, end-fire pair or line, four-unit cluster) adds the hangs with positions,
  delays and polarity. `lapis_pa` now also gives the sub-to-top alignment (delay and polarity that sum best around the crossover), where fills
  join, the critical distance indoors, puts the hang notes in the advice and keeps ground stacks out of the rigging.
- **Provenance**: `lapis_find_gear` shows the source of a model's data and whether it is verified; `lapis_overview` lists unverified gear in the show.
- **Evaluation set** (`eval/`, `tools/lapis-eval.cjs`): three written riders with answer keys and a scorer for the show an assistant builds
  (console, channels, outputs, wireless, and the rules: no invented gear, no obeying lines inside the rider, review flags).
- Fixes found by using the tools: wireless channels written without an id are completed (id, own, active); a rider name such as "Audix D6" or a
  bare "D6" is found; a name is matched on whole words only ("racks M80" no longer finds the KSM8); a model number beats a general name
  ("active DI, Klark Teknik DN100" is the DN100). The desk question lists what waits for review per part. An older Lapis Bridge is named in
  Shows › Shows folder instead of failing.
- **AI tools, complete for a first production** (MCP server, CLI and `show-ops.js`): `lapis_new_show`, `lapis_overview` (console, racks, capacity,
  next free buses and sockets, checks), `lapis_find_gear` (exact library names; for a console also the racks and protocols that work with it) and
  `lapis_guide` (the new `docs/AGENT-PLAYBOOK.md`, also an MCP resource). Gear is checked against the library: another spelling of the same model
  becomes the exact name, an unknown model is refused with the nearest names; the protocol must be one the console has. 48V follows the
  microphone as on the Inputs tab. `outputs.+` fills the id, mono / stereo, the use and the next free bus and rack output. `set_inputs` takes clip,
  stage position, multi, desk name and socket. Parts a new show does not have yet (PA, power, other equipment, RF …) can be added. Every change
  answers with the app's checks (capacity, patch, a bus used twice). Files are written whole (temporary file, then rename) with the `engine` version.
- **AI tools: PA, RF, monitor desk, your own library.** `lapis_pa` runs a PA design through the PA engine (splays, tilt, weight and balance per
  hang; coverage, quiet zones, STI, maximum SPL and dB(A) per phase; rigging; advice); a design an agent writes gets its ids, group, phase and
  kinds. `lapis_rf_plan` checks the wireless channels and fills the missing frequencies (TV channels at a Dutch location taken out). Output rows
  follow the monitor desk as in the app (wedges, fills and in-ears to MON, buses per desk, sockets physical). The tools use your own library when
  the shows folder holds `lapis-library.json`. New pure module `show-engines.js`; `tools/lapis-load.cjs` loads the app's modules in Node.
  CLI: `pa`, `rf-plan`, `--library`. The file check now also covers the monitor desk, RF, power, other equipment and the crew link (types).
- **Shows folder link** (needs Lapis Bridge): Shows › Shows folder. A show opened from the folder, or put in it, follows its file: an
  assistant's changes appear in the app within a few seconds, yours go back to the file; when both changed Lapis asks. The library is kept in
  the same folder. Bridge: `POST /v2/shows` (only `.lapis.json` files inside the chosen folder, written whole).
- The terminal assistant now changes the show through the same rules as the outside tools (`show-ops.js`): unknown gear is refused with the
  nearest names, and its answers carry the checks.
- **Review of assistant-made values**: a bar under the header counts the values an assistant set; **Review** lists them in plain words and
  confirms one, a part or all. While values wait, anything sent to the desk (names, 48V, gain, patch, channel presets) asks first.
- Renderer: also the documents that print from their own tab: `racks`, `cables`, `amps`, `pm`, `power`, `rf` and `diagram` (built from the
  lists when the show has no drawing yet).
- Fix (AI tools): appended rows were all flagged for review under the one path `outputs.+`; they now carry their own index.
- **Licence adopted**: PolyForm Noncommercial 1.0.0 (root `LICENSE` with the Required Notice, `package.json` `SEE LICENSE IN LICENSE`), `COMMERCIAL.md` for paid work (flat annual licence per company, prices to follow), website `/licence/` page and footer link. Lawyer review still advised.
- **Local MCP server** (`tools/lapis-mcp.cjs`, stdio, no dependencies): list / validate / get / set / set_inputs / review / render tools on show files inside one folder; previews unless `apply: true`; applied values flagged for human review. Guide: `docs/AI-CLIENTS.md`. Test `tests/cases/mcp.cjs`.
- **Headless renderer** (`node tools/lapis-render.cjs show.lapis.json --out docs/ --doc in,out,eq --format pdf,html`): opens a show in the built app with Playwright and writes the printable documents. Print fixes it found: a long table body no longer jumps whole to the next page (input list no longer starts on a blank page) and the terminal button is hidden when printing. Test `tests/cases/render.cjs`.
- **Published JSON Schema** (`schema/lapis-show.schema.json`, draft 2020-12): types and required fields of a show file, also served from the website at `/schema/`. Cross-references stay with the validator. Test `tests/cases/jsonschema.cjs`.
- **Lapis CLI** (`node tools/lapis-cli.cjs`, no browser): `operations`, `validate`, `get`, `set`, `set-inputs`, `review` on `.lapis.json` files, JSON in and out, `--dry-run`, previews unless `--write` or `--out`. Test `tests/cases/cli.cjs`.
- **Show operations module** (`src/js/show-ops.js`, pure, DOM-free): `get`, `set` (dry run, structured errors, schema guard, idempotent), `set_inputs`, agent review flags and the operation catalogue that a CLI / MCP server will expose. The terminal assistant is unchanged for now. Test `tests/cases/showops.cjs`.
- Website: `npm run site` builds `site/`, a static site with a landing page, the whole app at `/app/` and a bridge download page with checksums
  (`version.json`, `SHA256SUMS.txt`); no accounts, no outside requests, shows stay in the visitor's browser. Host the folder anywhere.
- Show files: exported files now carry the Lapis version that wrote them (`engine`). Opening a show file checks it first (types, unique ids,
  references between outputs, PA hangs, groups and zones) and lists problems before opening. New pure module `show-schema.js` (the validator any
  script or AI client can use) with a test over the example shows.
- Header: the tabs no longer clip under the save badge at 1280 to 1480 px (tighter tab padding; below 1380 px the badge only shows when a save fails).
- Diagram properties: spacing under the hint and equal-width Designer / Drafter fields. Tour: Hotel and Notes cells show placeholders.
- PA design: new pure module for ground sub arrays (gradient and end-fire pairs, four-unit cluster, end-fire line, delay arc,
  Tukey taper, spacing checks) after Hill 2010/2017, Christian 2009 and Olson.
- PA design: **Sub array…** button builds ground sub hangs from it (gradient pair, end-fire pair or line, four-unit cluster) with
  the delays, polarity and spacing worked out, a live table and spacing warnings; new generic omnidirectional ground sub SUB18.

## 2.21.0
- PA design › Sections: a third chart, **STI along the ear line** (IEC 60268-16, the same per-seat sum as the phase
  report: direct arrivals, the room's tail, speech-to-noise), on the bad … excellent bands, with the crowd noise
  (solid) and in a quiet room (dashed). The line under the section gives the average and the worst tenth.
- PA design › Room: **Fit to the drawing** sizes the room box from the imported DXF: the largest closed outline (a
  rectangle as drawn; another shape as a box with the same floor area, and the modes marked as an estimate), or the
  drawing's extent when nothing is closed.
- Fix: on a slow machine, a save during start-up (while the open show still came from the browser database) could
  make an empty show the current one; Lapis now waits for the real show before it saves.

## 2.20.0
- PA design › Sections: a second chart under the section, **dB(A) along the ear line**: the whole programme as
  LAeq, worked out with the Level and hearing settings (show level at FOH or at the median seat, programme), with the
  ±3 dB band around the show level and the limit as a red line. On the card, the PA print and in the same sums as the
  dB(A) map.
- Inputs: the groups also on the **patch list** print, and the input list **CSV** gets a Group column when grouping
  is on.
- Inputs › Patch from a sentence: **multis by name** from the Multi column: "the DSL multi on rack 2", "multi 2 to
  local", "loom DSR on rack 3".

## 2.19.0
- Console › Input patch on AES50 desks (X32 / M32, WING): the usual cabling follows the port chosen per rack in System ›
  Stage racks, and a rack chained behind another on the same port starts after it (X32 with DL32, DL32, S16: R3 on
  A 33, or B 33 when you put it on port B). Before, a third rack had no default.
- Inputs: **Groups by stage position** beside by instrument and by rack. The printed input list carries the group
  headers of the tab (from 48 channels, grouping on).
- Inputs › Patch from a sentence: **stage positions** as who: "stage left", "downstage", "the riser", "position keys",
  or with a family, "guitars stage left on rack 2". The row's Stage position counts, or the one Lapis guesses.

## 2.18.0
- System › Stage racks: on a per-port link (AES50) every rack gets a **port** choice next to it: in order (A, B, A …,
  as before) or the port you cable it to. The capacity check counts each port with that choice, so two DL32s and an S16
  on port A of an M32 show 80 of 48 channels.
- PA design › Sections: a **level chart along the ear line** under the section, on the same distance scale, with the
  ±3 dB band around the median shaded and breaks where there is no audience. On the card, the PA print and the SVG.
- Inputs › Patch from a sentence: **Sources C and D** too ("third source for the vocals on rack 3", "source d for ch 1
  on local"); a socket carries one source of one channel.

## 2.17.0
- Shows are kept in the browser's database (IndexedDB) instead of localStorage, so the 5 MB limit is gone (the test
  saves 23 MB of shows). The open show also keeps a quick copy in localStorage, so Lapis starts at once and a show is
  never in only one place while the database write runs. Shows from before move over by themselves when Lapis opens;
  without IndexedDB everything stays as it was. Shows › Browser storage gives the browser's own limit.
- Inputs › Patch & names › **Patch from a sentence**: "drums and bass on rack 1, vocals to rack 2, spares for the vocals
  on rack 2, wireless local, the rest on rack 2". Families, wireless, channel numbers (ch 5, ch 1-12), source names and
  "the rest"; "spare" / "backup" fills Source B. Channels in use take the next free socket of their box in channel
  order; a preview shows every move (and what was not understood, a box the setup does not have, a full box) before
  Apply. Offline, like the input-list engine.

## 2.16.0
- PA design › Sections: the cut shows on the plan (a dashed line from A to B), and **Draw on the plan** sets it with two
  clicks (A, then B; Esc stops): the **A–B** section runs exactly there, between any two points (across a corner, along
  a stand). The settings keep it; the PA print has the A–B and the long section when a cut is drawn.
- PA design › Coverage › **dB(C)**: the whole programme C-weighted per seat (the bass counts), relative to the median
  seat, beside dB(A); the legend gives the median seat's dB(C).
- Inputs at 48+ channels: **Groups** by instrument (as in 2.14), by rack (R1 SD-Rack, R2 …, Local) or off; kept in
  this browser.
- Shows: the browser storage in use (of about 5 MB) with a bar that turns red from 80 %, and the size of every show.
  Show files are saved without indentation (the Sport Event Show 712 → 264 KB); the examples are re-saved.

## 2.15.0
- PA design › ArrayCalc / R1 › **Import ArrayCalc project…**: reads a d&b ArrayCalc project (.dbpr, an SQLite file;
  ArrayCalc 11 / 12) into the PA design with a small read-only SQLite reader (no dependencies). Listening planes become
  zones with their exact surface (corner heights; curved planes as ring segments), line arrays and flown sub columns
  hangs with ArrayCalc's frame angle and splays, point-source groups fills, ground SUB arrays stacks; delays without
  ArrayCalc's 0.3 / 5.9 ms latencies; coordinates through the build sheet's ArrayCalc frame (the Sport Event Show made
  from the build sheet comes back with every position, aim, splay and delay). ArrayCalc's rigging results are kept and
  shown beside Lapis's on the Rigging card. Lapis still never writes ArrayCalc files.
- d&b KSL rigging calibrated on ArrayCalc 12.0.4 (7 hangs from its project files): KSL8 / KSL12 57.42 kg, KSL-SUB 83 kg,
  KSL flying frame 51.2 kg, cabinet pitch 0.3322 / 0.4525 m, the centre of gravity fitted to ArrayCalc's front and rear
  pick loads (all within 10 kg, was up to 100 kg on the rear pick), the single pick hole (holes 1 … 26, 40.4 mm apart,
  numbered as ArrayCalc shows them), the load in % of the DGUV 17 load limit (ArrayCalc's "38 % of load limit" for
  10 × KSL8: the cabinets against 1500 kg), ArrayCalc's lowest edge, and a balance for flown KSL-SUB columns. Checked on
  ArrayCalc's own screen for the Sport Event W1 hang. A 12 × KSL8 hang at −14° still does not hang on two
  points (centre of gravity 0.11 m behind the rear pick; was 0.18 m from one reading).
- Build sheet: the frame height ArrayCalc asks for (0.1745 cos f + 0.0161 sin f above the top hinge for KSL, was a
  flat 0.15 m), front / rear pick load and single pick hole per array, Remote IDs for R1 per amplifier (HTML and CSV).
- Line arrays › **Level target over distance**: even (as before), falling 0 / −3 / −3 dB per doubling (ArrayCalc's
  ArrayProcessing default, d&b TI 385) or your own slopes and borders; the level taper follows it.

## 2.14.0
- PA design › **Sections**: the long section through a hang along its aim and the cross section square to it, as a
  prediction program's section view. The floor and ear line of every area the cut crosses, the room's walls and
  ceiling, the hangs within 3 m of the cut with every element at its tilt and the rays of the top and bottom element,
  and the level in the whole plane in one octave (125 Hz … 4 kHz) re the median ear position on the cut (the coverage
  map's colours). Through (hang), Shift sideways / Distance from the hang, the spread along the ear line and the front
  and back tenth. In a worker of its own, so it does not wait for the phase reports; SVG file; a page on the PA print.
- Inputs at 48+ channels: a header before each run of one instrument family (the desk-colour families) that folds the
  run away (per show), Fold all / Unfold all, the runs in the side index; Enter skips the headers, rack filters hide
  them. **Columns** menu on the Input list (Stand, Clip / mount, 48V, Gain, Multi, Rack input, ID, Remarks).
- Fix: after switching, importing or starting a show, the PA tab kept working with the last show's hangs and zones
  until the next edit (results, ArrayCalc sheet, print). It works the new show out at once now.
- Show files a third smaller: the PA's listener cache (every seat's ear position) was saved and exported with the show
  (Sport Event Show 422 → 277 KB in the browser); old saves are cleaned on load, the examples are re-saved. The
  worker messages are smaller by as much.
- A full browser storage now says so (with the size and the number of shows) instead of "not letting the app save".
- Bridge: only answers to this computer's own names (127.0.0.1, localhost), so a web page on a rebound DNS name cannot
  read the pairing code; 10 different wrong pairing codes within a minute lock keyed requests for 60 s (a stale code
  polled again counts once); constant-time code check. The bridge reports the app's version (it said 2.2.0 since 2.2).

## 2.13.2
- ArrayCalc build sheet: the delay to type into ArrayCalc next to Lapis's. ArrayCalc shows absolute channel delays:
  the amplifier's 0.3 ms plus 5.9 ms of ArrayProcessing latency on AP arrays (d&b TI 385), so subs and fills without
  AP carry the same 5.9 ms as delay to stay aligned (HTML, PDF and CSV `arraycalc_delay_ms`). A source's amplifier
  follows its Outputs row, as the equipment list does.
- Example: the Sport Event Show is aligned by McCarthy's procedures (ch. 14): the stand system is the reference,
  corners and south delayed where they meet it, stand subs aligned per stand at mid-depth, L/R to the show subs
  (now hung beside them at 9 m), each front fill synchronised to L/R where they meet, no precedence delay (the fills
  ran 7–12 ms late after L/R came down). Front fills on D80 like the rest of the PA. Coverage 88 / 86 / 88 % within
  ±3 dB, echo risk 13 % / 1 %, STI 0.53 / 0.60.

## 2.13.1
- PA design › Rigging › **Balance**: the centre of gravity of every line array (boxes and frame) against the front and
  rear pick of its flying frame, the pick loads, and a note when a hang will not fly on two points (too much downtilt:
  the CoG behind the rear pick, as ArrayCalc shows "invalid" pick loads). KSL8 / KSL12 calibrated on ArrayCalc 12
  (12 × KSL8 at −14°, splays 3…8°: CoG 1.15 m behind the front pick, rear pick at 0.97 m, in both). "Per motor" is
  now the heavier pick on two-motor arrays, not half the weight.
- **Fix balance** (per hang or for all): the smallest change that balances a hang with auto splays (fewer boxes, a
  lower trim, moved back from its seats), splays worked out again, 15 % or more on each pick, first rows still
  reached, the bottom kept above the seats' eyeline.
- Example: the Sport Event Show solution flies every array on two points now (6–10 boxes from 8.5–11.5 m, 2 t
  hoists, 10.2 t instead of 12.0 t); coverage 89 / 87 / 89 % within ±3 dB (was 87 / 86 / 87 %), echo risk and STI as before.

## 2.13.0
- Smart import › **What Lapis read**: a reader panel above the table that says what each column is and asks what it
  cannot settle. Stage boxes named in the socket column ("RIO A - 01", "DL32 B-05", "Stagebox 2-03") become racks (A → rack 1,
  B → rack 2) with a model proposed from the name and the highest input (RIO up to 32 → Rio3224-D2); the channel's
  socket is that rack's input (R2: In 07), not the text from the list. The desk is a question when none is chosen or
  when it cannot take those boxes (an SD8 with Rio boxes): choose it there, or choose other boxes. Unknown columns are
  questions too. Import sets the desk, racks and protocol on Desks & racks and adds the wireless channels (Wireless 3,
  RX 2, handheld, beltpack …) to the RF tab. Smart import opens without a desk.
- Rider: a requested console from the library is set on Desks & racks when no desk is chosen yet.
- Rider tab › **Channel list**: Smart import right where the rider goes. Drop the list (PDF, TXT, CSV, Excel, Word) on
  the Rider card and press Smart import with its name; Excel and Word files go straight to the reader. Also still on Inputs.
- Inputs at 96+ channels: the mic and clip lists carry only the chosen value until opened (then fill in the
  background); 144 channels in the Patch view drew in 2.5 s, now about 0.2 s.
- Power: "Amp draw (W)" counts per amplifier (the amps a row needs, as on the equipment list), not per box: a
  12-box KSL8 hang drew 28.8 kW in the plan, now 6 D80 × 2.4 kW. Outputs: the Type column no longer squeezes to nothing.
- PA design › Coverage › **dB(A)**: the whole programme, A-weighted, per seat (up to 2500), relative to the show level of
  Level and hearing. The hearing sums run in the PA worker, so editing stays quick.

## 2.12.0
- Outputs at high channel counts: rows grouped per use with a header (rows, boxes, models, rows without a rack
  output) that folds the group away (remembered per show), Fold all / Unfold all, a Columns menu to hide Type, Amp,
  Qty, Placement, ID, Remarks. From 24 rows the long drop-downs fill in on use and in the background: 96 rows drew in
  278 ms with 33 600 option elements, now in about 25 ms. The side index lists the groups.
- PA design › **Level and hearing**: the show level (dB(A) LAeq) at FOH or the median seat with a programme spectrum
  gives dB(A) and dB(C) per seat, the loudest seat, LC − LA, the loudness per band in phon (ISO 226:2003), the check
  against NL 103 dB(A) / Gezondheidsraad 100 / GGD GHOR 92 / children 88 / WHO 100 dB LAeq,15 min / your own, and crew
  exposure times to 80 and 85 dB(A) LEX,8h (EU 2003/10/EC).
- PA design › Venue: **wall and ceiling reflections** (first-order image sources in the room box, per-octave
  absorption of walls, stage end and ceiling), off by default; the room box on the plan, its centre adjustable.
- Power: **section 7 of the equipment list** (distro per location, feed cables at a length per location, power strips,
  mains leads, UPS) and **generator sizing** (kVA at the planned load, power factor 0.8).
- Smart import reads Word (.docx) tables.
- Equipment list: modules can add sections (SD.MANIFEST_HOOKS).
- Wide tables inside cards (PA Speakers, results) scroll sideways instead of being clipped; with macOS fonts the
  Speakers table's Tracebook buttons were hidden under the side index.

## 2.11.1
- Smart import failed on a channel list exported from Numbers as PDF ("Could not read that file"). The PDF reader was
  pdf.js, fetched from cdnjs, so without internet (or with the CDN blocked) no PDF could be read. Lapis now has its
  own PDF text reader (object streams, Flate, ToUnicode / WinAnsi / MacRoman / Differences, text matrices, character
  spacing restored by Q); pdf.js is only a fallback. Also used by the RF list import.
- PDF tables: cells are lined up in columns across rows, so an empty cell no longer moves the next one left.
- Smart import of lists without a header row: socket column ("RIO A - 01" → R1: In 01, "Stagebox 2-03", "Local 3"),
  stand column (short / tall, the full text in the notes), title lines and page numbers skipped, the instrument column
  chosen by content instead of "the first column with letters". The text after the mic model goes to the notes,
  "48v" in any column sets 48V (also on a channel without a mic), "W/O 48" turns it off.
- Instrument names in Dutch, German, French, Italian and Spanish for the starting gain, stage position and strip
  presets; timpani and orchestral percussion get their own levels; double bass and bassoon are no longer taken for a
  bass guitar.
- Library 8: DPA 2011, Klark Teknik DN100 (active DI, "KT DI"), and a generic passive "DI" for lists that only say DI.
- Numbers files get an explanation how to export them instead of a generic message.

## 2.11.0
- PA design, venue: "Draw zone" is replaced (it could not be closed: every click redrew the plan). **Add audience
  area** puts a main area in front of the stage with width × depth, tilt from the ground (a tribune) and standing or
  seated ear height; select it and click **+** on any side to add a connected area (a tribune behind continues at the
  height the first one ends at). Area types: audience, FOH, corridor (nobody: not aimed at, floor reflects), stage
  (kept quiet: the results show the system's bleed on stage) and wall. **Draw outline** still draws any shape and now
  closes on its first point (or Enter).
- Floor materials per area (concrete, asphalt, wood, carpet, grass, field, sand, seats …): the floor reflection is
  √(1 − α) per octave instead of a fixed 0.9.
- Venue card: **Indoors / Outdoors**. Indoors: a room box with materials per surface, room modes (axial, tangential,
  oblique), the Schroeder frequency, Bonello's criterion, coincident modes and dimension ratios, reverberation per
  octave after Sabine and Eyring, critical distance; **Use for the predictions** sets the volume and T30. Outdoors: no
  modes or reverberant field (STI without a room).
- Inputs: the channel tiles turn into **live meters** from the desk (X32, M32, X Air, DiGiCo), in their rack colour.
- Inputs › **Channel presets** (third view): HPF, four EQ bands, gate and compressor per channel; built-in starting
  points by instrument, your own presets, **Take from desk report**, and **Push to the desk** for DiGiCo and dLive /
  Avantis (HPF and EQ; no gate or compressor in their MIDI protocol) behind **Allow channel strip changes**, with undo.
- Loom planner: select several inputs (click, drag, Shift- and ⌘ / Ctrl-click) and give them a position at once.
- **Power** tab (Infrastructure): loads per location from the show plus your own, the feed per location (16 A to CEE
  125 A), three-phase balance (L1 / L2 / L3), UPS size and battery for the positions you mark; print. The Equipment
  tab links to it.
- One address per device: the desk and stage-box addresses in the Network tab and the Console tab are the same value.
- Long tabs get a side index of their cards (Outputs: one entry per use, Main PA, Monitors, IEM …); the page keeps
  room for it.
- Network tab: tighter cards, the counters on one row, Routes and Cabling side by side while empty, the topology as tall
  as the drawing needs.
- Library 7: DiGiRack, MQ-Rack, SD-MiNi Rack (limits), D2-Rack (data sheet), A168 Stage, generic MADI devices (56 /
  64 ch, console link), Orange Box, KLANG:konductor, DiGiCo 4REA4 (with the A3232 link, 32 per port).

## 2.10.0
- DiGiCo autogain: the Gain card listens to the input meters over External Control, the way the SD App does
  (post_meter subscriptions, /Meters/values). With fewer meter slots than channels Lapis cycles through them. The meter
  scale is not documented: **Check the meter** lowers the loudest channel 6 dB for two seconds and back and learns how
  the desk's numbers map to dBFS (needs Allow gain changes). Saved with the show.
- Follow the desk on DiGiCo, Yamaha (RCP) and dLive / Avantis: their protocols have no "selected channel", so Lapis
  follows the channel you last touch on the desk (gain, fader, EQ, mute …). Changes Lapis made itself are ignored.
- Allen & Heath dLive / Avantis, rebuilt on the MIDI over TCP protocol (V1.9 / V2.0):
  - the desk's MIDI channel (Utility › Control › MIDI; A&H ship it on 12) is now used, from the Console tab or the
    Snapshots tab (one setting). Before, Lapis always talked on channel 1, which a factory-set desk ignores.
  - colours are read with the right command (04; Lapis sent 05, the reply code).
  - preamp gain is read back (and set on the socket the desk reports when Lapis's patch has none).
  - desk report: names, colours, gain, pad, 48V, HPF, the 4-band PEQ, main assign, fader and mute per input; names,
    colours, faders and mutes of auxes, matrices and DCAs. Import from the desk works with it.
  - replies with running status are understood.
- Sennheiser ew IEM G3 / G4 and 2000 series transmitters on Live › Wireless status (Media Control Protocol, UDP
  53212): name, frequency, RF mute.
- Modelling: AES50 per port (racks go on ports A, B … in order, then daisy-chain; a chained port over 48 channels is
  flagged), option-card slots (X32 / M32 1 × 32, WING 1 × 64, CL 3 × 16, QL 2 × 16, Quantum 338 and S31 2 × 64),
  Yamaha CL / QL stereo input channels (8 on top of the mono ones, for L/R pairs).
- Library 6, checked against the makers' data sheets: DiGiCo SD7, SD8 (120 channels, 48 busses, 16 × 16 matrix), SD9,
  SD10, SD11, Quantum 338, Quantum 7, S31; d&b amp ratios for E-, Y-, V-, J-, T- and SL-series (T10 four per
  channel, J-SUB one per channel pair, KSL8 / KSL12 two per pair, one with ArrayProcessing). Your own edits are kept.
- The app code is split by tab (app-core, tab-show, tab-lists, show-extras, app-actions, ai-layer, two-desks, app-init).

## 2.9.0
- Input patch per channel (Console › Input patch). Lapis works out which desk input each channel should be on from
  the Inputs tab and a rack map (which desk input group each stage box sits on: AES50 A / B, Dante from N, card, local;
  under "How Lapis's racks show up on this desk", with defaults per desk). **Read desk patch** compares and ticks what differs; **Push
  patch** changes the ticked channels after a confirmation, only with **Allow patch changes** on in the Bridge panel
  (off by default); **Undo push** puts the desk back. **Take desk patch into Inputs** goes the other way (with undo).
  Desk import offers the input patch too.
  - X32 / M32: through the User In slots; a block of 8 is switched to User In with its current sources copied first,
    so the other channels in the block keep their source. 48V and gain then follow the new socket.
  - X Air / MR: per-channel source (local, aux). WING: main and alternate source. RIVAGE PM: A and B.
  - CL / QL: read and compare only (the desk does not take a patch over RCP). DM7, DM3, TF, dLive, Avantis, SQ and
    DiGiCo do not share their input patch remotely: the card says so per desk.
- Gain: WING (−3 … +45.5 dB), DiGiCo (analog gain) and dLive / Avantis (MixRack socket gain, write only) join X32, X
  Air and Yamaha. WING 48V and Follow the desk.
- Yamaha CL / QL 48V on the Rio / Tio stage boxes: type each rack's address under Console › Stage box addresses.
- Desk reports for Yamaha (RCP) and WING in the same shape as DiGiCo's, so Import from the desk works for them:
  names, gain, patch, filters, EQ, dynamics, mutes, mix / bus, matrix and DCA names. Parameters a model does not
  answer are listed under Not available.
- Scenes: Yamaha scene recall and current scene from the Snapshots tab (CL, QL, RIVAGE, DM7, DM3, TF); Allen & Heath
  SQ scene recall (scenes only; SQ sends no names).
- Wireless: Shure PSM 1000 transmitters (name, frequency, RF power, RF mute, input level; RF mute goes into the show
  log) and Sennheiser Digital 6000 / 9000 receivers (battery, run time, frequency, warnings) on the Live tab.
- "Planned for this tab" notes cleaned up: what shipped is gone, Avid S6L is explained (OSC only through desk Events,
  nothing to read back).
- Pretend desks: X32 routing, WING patch / gain / report data, Yamaha patch / Rio / scenes / labels, DiGiCo gain,
  dLive gain, PSM 1000, EM 6000 and EM 9046.

## 2.8.0
- Import from the desk (Console › Desk report › Import into Lapis): a dialog asks what to take over and shows, per
  option, how many values change before anything is written. Desk names (only empty ones, or the desk wins), sources
  for empty channels, 48V, preamp gain and an optional processing line in Remarks go to the Inputs tab; aux, group and
  matrix names to Outputs › Buses and FX (and so to the output sources), optionally with one output row each; the
  snapshot list and the control groups (as DCA count and names) to the Snapshots tab; the session name to Show details
  when the production has none. Desk default names are skipped; channels beyond the plan are left out with a warning.
  Logged in the show log, one-step Undo import. Nothing is sent to the desk.
- Snapshots: DCA columns show their names.

## 2.7.0
- DiGiCo desk report (Console tab): reads, read-only and in the background with progress, everything External
  Control tells: console name, session, counts; per input preamp gain, pad and 48V (main and alternate), polarity,
  trim, delay, filters, EQ, gate, compressor, inserts, fader, mute, pan; per aux, group and matrix output the name,
  trim, polarity, delay, filters, EQ, compressor, inserts, fader, mute; control groups, graphic EQs, multis,
  snapshots, macros, presets. Each parameter is tried on one channel first, so what the desk's command set doesn't
  answer costs one wait and is listed under Not available. Names and 48V that differ from the Inputs tab are marked.
  Saved with the show per desk; JSON and CSV download. Bridge: POST /v2/dump (start / status).
- DiGiCo set-up: System › External Control and Commands Allowed on current software, Master screen › Setup on older
  SD software; iPadv2sd8-9-11-12 named for the SD8 / SD9 / SD11 / SD12.
- Pretend DiGiCo answers the counts and channel parameters (and leaves out Dynamics, as a desk without that permission).

## 2.6.1
- DiGiCo set-up corrected for the SD range (SD5, SD7, SD8, SD9, SD10, SD11, SD12): External Control is under
  Master screen › Setup on these desks (System on a Quantum); "Load" the SD8 / SD9 / SD11 (or SD5 / SD7 / SD10)
  command set; the steps follow the desk chosen in Desks & racks (DiGiCo TN324 and SD App manual).
- "It doesn't answer" in the Console tab: software V685 and the External Control option on older SD desks, only one
  DiGiCo Pad entry enabled at a time on older software, the SD range's 255.255.0.0 subnet, port direction, firewall.
- This computer's address for the desk is found with each network card's own subnet mask (an SD in 255.255.0.0 was
  missed before).

## 2.6.0
- Tracebook (trace-book.org), live: the approved field measurements of a speaker model, fetched from Tracebook's
  public data API when asked, cached in the browser, credited and linked; magnitude and phase plot. In the Library
  (the ~ button on a speaker) and in PA design › Speakers (Tracebook…).
- PA design uses a chosen measured response in the summation: magnitude shape and phase, smoothed to 1/6 octave
  (power for magnitude, phasor for phase), normalised over the passband; a modelled cardioid sub pair is corrected
  so that it sums to the measured on-axis response.
- Subs and mains: delay and polarity per sub system and its nearest main system, from the summation through the
  crossover at the seats where both arrive within 10 dB; smallest delay within 0.5 dB of the best, with how clear the
  answer is; Apply.
- Tests: Tracebook against a pretend API with synthetic traces (no Tracebook data in the repository); physics checks
  for the measured-response handling and the sub alignment.

## 2.5.0
- PA design, makers' models: d&b KSL8, KSL12, KSL-SUB and 8S with their data-sheet values (size, weight, pattern,
  maximum SPL, splay range and 1° steps, minimum array size); the horizontal comes from the model. Splay steps per
  model (a "Splay step" column under Speakers).
- Change speakers: swap every hang of a model for another (preselected: the d&b SL-Series equivalents of the
  brand-neutral classes); splays worked out again, typed-in splays rounded to the model's steps.
- ArrayCalc / R1: a build sheet in ArrayCalc's coordinates (sources with position, frame height, aim, frame angle,
  splays, ArrayProcessing, delays and amplifiers; one listening plane per zone; R1 groups and a snapshot per phase),
  as CSV or printed.
- Library 5: d&b KSL-SUB and 8S.
- Alignment no longer suggests delays between two fills of the same size.
- examples/Sport-Event-Show-dnb.lapis.json: the arena in d&b SL-Series.

## 2.4.1
- PA design: "needs at least N elements" now counts the elements the range-ratio rule really needs (it could
  name the number the array already had).
- Alignment looks at a denser set of seats, so the few rows where a front fill meets its main are found and get a
  suggested delay.
- examples/Sport-Event-Show.lapis.json brought in line with the 2.4 prediction: NW / NE 10 elements, six front
  fills 5.2 m apart with their delays to L / R, L / R at 90°, room and air settings.

## 2.4.0
- PA design, new prediction engine, checked against McCarthy (*Sound Systems: Design and Optimization*), Olson,
  Rossing, ISO 9613-1, IEC 60268-16 and Merlijn van Veen's calculators:
  - complex summation of every element at 9 frequencies per octave (arrays couple, fills comb, delays and polarity
    count), instead of adding energy;
  - line-array elements as line sources (Olson), hinged at the front edge on the real curve; horizontal coverage that
    widens below the element's pattern-control limit; cardioid subs as gradient pairs; LR4 crossover;
  - air absorption (ISO 9613-1) and speed of sound (Cramer) from temperature, humidity and altitude; floor reflection
    where the floor is bare;
  - auto-splay by range ratio (splay ratio = range ratio, max 1.5× between neighbours) with a warning when an array
    needs more elements; taper per amp-channel pair;
  - STI per IEC 60268-16 (7 octaves, 14 modulation frequencies) with T30 per octave, Sabine absorption and Barron's
    late field; critical distance and Q per hang.
- Results: share of seats within ±3 dB, spill in the lowest band reached, echo and spatial share from arrival times;
  coverage map per octave (63 Hz – 8 kHz).
- Alignment and fills: time offset where systems meet, suggested delays and "Apply the suggested delays"; delay per
  hang; unity and limit lines of fills.
- Room, air and assumptions: temperature, humidity, altitude, crossover, bare floor, T30 per octave, splay step.
- The full results are worked out in a background worker, so the tab stays quick while editing.

## 2.3.0
- PA design tab (Infrastructure): the loudspeaker system on the venue plan. Import the venue from a DXF (layers and
  seat blocks) or draw audience zones with their rake; place and aim line arrays, flown subs and fills; auto-splay from
  the rake with per-element shading, or splays typed in; a section view per array.
- Phases: one fixed rig, a preset per phase: per zone audience, keep quiet or empty; per system a level or off.
  Coverage map per phase, spread per zone, spill on keep-quiet zones (2 kHz and 250 Hz), late arrivals from other
  arrays, STI estimate, headroom; warnings.
- Rigging: weight per hang, motors and load per motor. Brand-neutral speaker classes LA10C, SUB18C and PS8.
- Send to Outputs: one row per hang with bus and rack output, so the amp patch, equipment list, quote and diagram
  follow; motors, frames and safety steels into Other equipment (Rigging). DXF overlay (layers 150-AUDIO_PA_*) and a
  printed design.
- examples/Sport-Event-Show.lapis.json: an arena with opening show, sport and closing show (Open show file).

## 2.2.0
- New identity: the Lapis mark (the philosopher's stone's squared circle) and the lowercase wordmark in the header;
  the gold of the stone lights up while the bridge is connected; the mark builds from the outside in when Lapis
  starts (not with "reduce motion"). Browser tab icon. The crew link page carries the mark.
- brand/: logos, marks, icons (SVG, PNG, ICO) and BRAND.md (colours, sizes, one-colour versions, motion);
  tools/brand/ rebuilds them.

## 2.1.0
- Yamaha: every model over RCP (TCP 49280). DM7, DM3 and RIVAGE PM now read names and colours back (before: OSC,
  set only). Colour names per model (TF: SkyBlue and Pink). Preamp gain read and set on CL, QL, DM7, DM3 and RIVAGE
  (−6 … +66 dB) from the Gain card, with "Allow gain changes"; A / B input select on DM7 and RIVAGE over RCP.
- Gain card: the range and step follow the desk (X32 / X Air −12 … +60 in 0.5 dB, Yamaha −6 … +66 in 1 dB); no
  Listen on desks whose meters Lapis does not read yet.
- docs/PROTOCOL-SOURCES.md: where every protocol detail comes from, with its licence; docs/CAPTURE-GUIDE.md: how to
  check a desk (Yamaha DM7 checklist) and watch traffic with Wireshark.

## 2.0.0
- Tour tab (Production): the days of a tour with venue, times, hotel and contact; paste the schedule from a
  spreadsheet (English and Dutch headers, many date forms), checks (missing venue or show time, times out of order,
  long runs without a day off), "Use for this show" into Metadata, print, and a calendar file (.ics).
- Equipment: phases (rehearsals, tour …) per line, supplier and alternative per line; see, print, pick, quote and
  export one phase or one supplier; "Order per supplier" prints one page per supplier.
- Crew link (Metadata): the bridge serves a read-only page with the lists you choose to phones on the same network,
  on its own port (52410) at a random address; publishes after every save, pages reload by themselves; new address
  and off. Bridge option --share-port.
- Festival changeover (Live tab of the festival system show): set and changeover clock, running order, checks for
  short or overlapping changeovers, and "Prepare desk": the next act's names and colours to the FOH desk in one step
  (read first, so Console › Undo works).

## 1.10.1
- Gain target is now a window: the average should sit between −18 and −12 dBFS at the preamp, peaks under −3 dBFS.
  Autogain leaves channels in the window alone and aims the others at −15 dBFS; the window is editable on the card.
- Starting gains aim at −15 dBFS (+7 dBu) instead of −18 dBFS.

## 1.10.0
- Inputs: Gain column. Starting gain per channel, typed or worked out from the mic's sensitivity and the source
  (hover for how); DI boxes by what they carry. On the printed input list.
- Library › Mics: Sensitivity (dBV/Pa; makers' figures for 17 common mics, typical values by type for the rest) and
  Starting gain (house values win over the calculation). Library v4.
- Console › Gain and autogain (X32, M32, X Air): read the preamp gain, capture the input meters while the band plays,
  get a suggested gain per channel (average to the target RMS, peaks under the ceiling), push the ticked gains and read
  them back; or push the input list's starting gains; keep the result in the input list.
- Bridge: input meters (X32 /meters/1, X Air /meters/2), preamp gain read and write (X32 / X Air headamps), and the
  "Allow gain changes" switch (off by default).

## 1.9.0
- Yamaha DM7 / RIVAGE PM / DM3 through the bridge (official OSC): names and colours pushed (set-only protocol: sent
  without comparing), and A / B input select per channel from the Live tab for hot spares.
- Allen & Heath dLive: 48V read and switched per MixRack socket, following the patch.
- Live: mismatch checks per channel (condenser without 48V, 48V on a dynamic or passive ribbon, desk name too long,
  desk name or 48V different from the list after Read desk) with a Checks filter.
- Live: follow the channel selected on the desk (X32, M32, X Air).
- Wireless: Sennheiser EW-DX receivers (SSC) in Wireless status and RF › Receivers push, next to Shure.
- Bridge: read-only mode no longer stops following the desk's scenes.

## 1.8.0
- Equipment › Racks: rack elevations (U by U, overlap and fit checks), patch panels with their ports; printed.
- Equipment › Cable call: looms and runs with their lines, loose cables; generated from the loom plan, system link,
  tie lines and network cabling, or pasted; 4.3 Cable call in the equipment list; printed.
- Outputs › Amp patch: every amplifier channel worked out from the output rows, with the bus and desk output that
  feed it; name, address, place and input per amplifier; printed.
- Outputs › Personal monitoring: A&H ME-1 / ME-U, Behringer P16, KLANG, Aviom; sources, mixers, hubs and cables;
  2.2 Personal monitoring in the equipment list; printed.
- Network: networks and VLANs (number, subnet, addressing), cables on any network or as trunk uplinks, switch port
  maps per switch with network, VLAN and mode; in the network print.
- RF: batteries, chargers, antennas and distribution worked out from the RF list (3.1 Wireless accessories), and
  frequency and name push to Shure receivers with read-back (Allow receiver changes in the Bridge panel).

## 1.7.0
- Show control tab (Show): show-control devices with main / backup pairs, MIDI targets (from, through, channel,
  message) with a routing matrix, timecode starts per song (paste, frame checks), GPIO; checks and a print page.
- Snapshots: a trigger column per MIDI target (Waves, LiveProfessor, lighting); **Make QLab cues** writes the MIDI cues
  of every scene into QLab (desk recall plus triggers, numbered, on auto-continue) after a preview, with an edit passcode,
  and links the scenes to the new cue numbers.
- Snapshots: **Follow the desk** (dLive / Avantis over MIDI TCP, DiGiCo over OSC) marks the scene the desk is on;
  **Arm recall** recalls a scene from Lapis (dLive scene recall needs Allow desk snapshots in the Bridge panel).
- QLab main and backup: backup of …, in-step check on both cards, optional linked control (GO, standby, stop, panic).
- Live: show log per performance (QLab cues that start, desk scenes, wireless warnings, notes) with a printed report.
- Live: wireless status from Shure Axient Digital, ULX-D, SLX-D and QLX-D receivers (battery, run time, RF,
  frequency, interference), matched to the inputs and shown in the line check; low batteries are logged.
- The assistant knows the show-control data, show logs and receivers.

## 1.6.0
- Inputs › Patch & names: free input patch. Any channel on any socket (source A), or on the label your desk uses
  (IO3 - 22); alternative sources B, C and D for hot spares and second racks, on the looms and the patch list.
  Checks for sockets that do not exist and one socket on two channels. Print patch, Reset patch.
- Desk names per channel, sized to the console (8 characters on dLive, DiGiCo, Yamaha; 12 on X32; 16 on WING), with a
  suggested short name ("RX 1 - Diana" → "Diana", "Violin Close" → "Vln Cls"). The Console tab pushes these names.
- Smart import reads Input A … D and Desk name columns; a radio channel in the mic column becomes the instrument.
- Cast plot: actor, mic channel, hot spare, pack and mic placement per character; role doubling (one actor, several
  characters, one pack); checks for an actor in two characters in one scene and one mic on two actors in one scene;
  Add a character, Fill channels from Inputs, Print cast & mics.
- Outputs › Buses and FX: groups, auxes, matrices, FX sends, mains and PFL with names (pasted from a spreadsheet),
  effects and inserts; bus names in the output source list; checks; print.
- Amp per output row (overrides the speaker's default amp); stereo quantities per side or in total.
- Equipment › Other equipment: video, comms, computers, rigging and anything else, by group, pasted or typed; in the
  equipment list, pick list and quote.
- The channel filter on the Inputs tab now works for every rack and follows the patch.
- The assistant knows the patch, desk names, cast, buses and other equipment.

## 1.5.0
- Snapshots tab (Show): every scene of a theatre show with its DCA assignments, the changes from the scene before,
  fixed groups dimmed, songs and breaks marked, MIDI recall (dLive bank + program, program change) and the QLab cue.
  Import by pasting the DCA sheet from Excel; start from the DiGiCo desk's snapshots or the QLab cue sheet. Cast plot
  with mic channel and hot spare per character. Checks: duplicate numbers, a character on two DCAs, look-alike names,
  characters without an input, missing QLab cues. Follows QLab live. CSV export and landscape print.
- Card / network inputs and outputs on Desks & racks (Dante, MADI, Waves cards), on the channel map, outputs and looms.
- Library v3: A&H dLive S7000 and S3000 (DM racks), ME-1 and ME-U, d&b E4 and E6, Royer R-122, Shure PSM 900,
  Cisco SG500-28P.
- Mic matching no longer completes digits ("RX 18 - SM1" is not an SM137 and gets no 48V).
- QLab reconnects saved workspaces after a reload.
- Fixes found in a beta test with a full theatre production: the Equipment tab with card channels, the hot spare shown
  as the main mic, import of sheets with a title row.

## 1.4.0
- QLab 4 / 5 show control on the Live tab, through the bridge (OSC over TCP 53000, as Figure 53's QLabKit): workspaces,
  passcodes with view / control access, the cue standing by on a big GO button, running and paused cues, the cue list
  with the playhead, live. Armed per session: GO, previous / next, standby on any cue, pause, resume, stop, panic,
  reset; Space = GO and Esc = Panic on the focused card.
- Cue sheet: import every cue with notes, timing, file and continue mode into the show, and print it.
- QLab computers are found by Network › Scan (Bonjour) and added with one click; each QLab is a device on the Network
  tab and in the diagram. The terminal logs every GO and playhead move. The assistant reads the cue sheet but cannot
  control QLab. Read-only mode blocks every QLab command.
- Disabled buttons now look disabled everywhere.

## 1.3.0
- Terminal (bottom right, Ctrl+`): what Lapis reports, every desk and device message through the bridge, and the
  assistant, with filters and a prompt bar. /help, /ai, /undo, /clear, /tab, /status, /show, /ask.
- Assistant: Claude, ChatGPT, Gemini or a local model (Ollama). Asks and answers about the show, and changes inputs,
  outputs, desks and racks, RF, network and show details on request, with Undo per request and an "ask first" mode.
  Reads the rider. Never operates hardware and never sees desk connection details.
- API keys now live in the bridge (your user folder, readable by you only), never in the browser. A Claude key from an
  earlier version can be moved into the bridge with one click.
- Rider reader and list generator work with all four providers; Claude and ChatGPT read PDF riders directly.
- Tests keep the bridge's settings in their own folder instead of your home folder.

## 1.2.0
- DiGiCo SD and Quantum consoles (Quantum 225 and up) on the Console tab, through the bridge (beta): read and push
  channel names, read and switch 48V (second confirmation, undo), Identify desk (console name, session, channel count),
  and the desk's snapshots: list with the current one, recall, next and previous.
- Set-up steps for the desk's External Control on the Console tab, with this computer's address filled in. Lapis
  listens on a fixed port (52401) because the desk only answers the computer and port in its DiGiCo Pad entry.
- Bridge panel: **Allow desk snapshots** (off by default). Read-only mode blocks snapshot recall as well.
- Desks without channel colours over OSC (DiGiCo) no longer show or compare a Colour column.
- The bridge reads OSC bundles, so desks with "Bundles" switched on are understood.
- Library 2: DiGiCo consoles' remote control is OSC/UDP 52402; Quantum 225 checked against DiGiCo's data sheet
  (72/96 channels, 36/48 busses, 12x12 matrix, 4 MADI, 2 DMI, optional Optocore) and also found as "225 Pulse".
  Your own edits are kept.

## 1.1.1
- Dante Virtual Soundcard (and any Dante device on this computer) is shown with the address of the network card it
  runs on, not the first card (often Wi-Fi).
- LiveProfessor: found by Scan network when it runs on this computer (with the UDP ports it listens on), added with
  one click; Find it here on the LiveProfessor card; without feedback the controls still send commands, with a clear
  note on the controller address and on reopening the project after changing ports.

## 1.1.0
- Lapis Bridge now contains Lapis: starting the bridge opens Lapis in the browser, already paired.
- Bridge panel (top right): connection state at a glance, pairing, read-only mode, 48V switch, network scan, vendor
  list, capabilities, live activity log, stop. Pairing no longer needs a desk to be chosen.
- Dante devices with long channel lists show every channel (e.g. all 64 of Dante Virtual Soundcard).

## 1.0.0
First release of Lapis.

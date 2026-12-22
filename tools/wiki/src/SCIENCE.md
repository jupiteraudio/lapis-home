# Lapis: methods, rules and sources

What Lapis calculates, by which method, from which source, and where the method stops. For people who want to check the numbers and for AI assistants that should answer from a named source (the `lapis_guide` tool serves this page with `topic: "science"`; MCP resource `lapis://science`).

Each entry says how far it is checked:

- **checked**: compared with the source's own numbers in the test suite (`tests/cases/pa-physics.cjs`, `pa-dnb.cjs`, `pa-subarray.cjs`).
- **follows**: built to the source's method, not compared number by number.
- **estimate**: a planning figure. Say so when you pass it on.
- **practice**: a working rule from an experienced designer, not a published source.

Nothing here replaces a measurement on site, the maker's prediction software, a rigger, or a frequency scan.

## Consoles, racks and links

The gear library (`lapis_find_gear`) carries, per model, where its data comes from (`src`), when it was read (`checked`) and whether it is `verified` against the maker's data. `lapis_overview` lists unverified gear in a show. Link capacities and their sources: `docs/PROTOCOL-SOURCES.md`.

Rules the checks apply (`lapis_overview`, `lapis_validate`):

1. The console's channel count limits the inputs: a 32-channel desk with 64 connected sockets mixes 32.
2. A link's capacity limits the rack I/O and falls with the sample rate (most links carry half at 96 kHz).
3. A rack fits a console only when the protocol, the maker's own pairing list and the sample rate all match. Dante or AVB racks of another maker carry audio only: no preamp control from the desk.
4. Consoles with a shared bus pool (Avantis, dLive, System T) take aux and matrix buses from one pool.
5. Two desks on shared racks: both must be able to read the rack; one desk owns the preamps; gain tracking works only within one maker's family; a sample-rate mismatch blocks proprietary links.
6. A digital split carries the smaller of what FOH can send and the monitor desk can receive. The monitor desk has no preamp control; 48V stays with FOH.
7. Equipment list: a stereo row counts per side, in-ear rows count packs, amplifier channels use the real channels per amplifier, cabling follows the link's topology (ring, star, point to point).

## PA design (`lapis_pa`)

| What | Method | Source | Status |
|---|---|---|---|
| Speed of sound | Temperature, humidity, pressure | Cramer 1993, as in M. van Veen's calculator | checked |
| Air absorption | Per frequency from temperature, humidity, altitude | ISO 9613-1 | checked against the ISO table and van Veen's calculator |
| Summation | Complex pressure with phase per source, not power; 9 points per octave | McCarthy, *Sound Systems: Design and Optimization* (3rd ed., 2016) 4.1–4.2, 7.2.5 | follows. Phase is nominal (flat, from the time offset), McCarthy's "quasi-phase" (7.2.5.4): right for boxes of one model, not for mixed models (mains with subs) unless measured traces are chosen |
| Line arrays | A line-source element per cabinet, per octave band | Olson, *Elements of Acoustical Engineering*; McCarthy | checked: a straight array one wavelength long is about 72° wide, halving per octave |
| Floor reflection | Image source, first dip and peak | van Veen's floor-bounce calculator | checked |
| Level over distance | Inverse square plus air | | checked (6.02 dB per doubling for a point source) |
| Splay and tilt of an array | Top box at VTOP, bottom box at VBOT: the ears at the highest and the lowest angle from the top and the bottom box (standing ears 1.7 m, seated 1.2 m above the floor or tread); splay ratio (smallest to largest) = 1 / range ratio (VTOP over VBOT distance), a geometric progression; quantity × average splay = coverage gives the box count for an even level, and the largest splay stays within the box's maximum; each splay rounded to the rigging's step | McCarthy 11.4.3 | follows (2.29). Checked on the Sport Event Show: 84–88 % of seats within ±3 dB at 1–4 kHz, as 2.28; on a hall with a balcony over the stalls the balcony went from 13 dB down to level. Estimate; the maker's software decides |
| Aim of a single box | VTOP and VBOT by angle; coverage needed = spread × range ratio (to 2 : 1); aim from the middle toward the far extreme in proportion, at it from 2 : 1; above 2 : 1, array or fill. Horizontal (a box given its own zones): FAR = depth / width at mid-depth, angle = 2 asin(1 / FAR) | McCarthy 11.3.1, 11.3.3–11.3.4 | follows (2.29) |
| Level target, shading | Level drop per doubling in front / central / rear areas | d&b TI 385 (ArrayProcessing) | follows, within 0 … −6 dB |
| Speech intelligibility (STI) | Direct sound, the room's reverberant tail, speech-to-noise, per seat | IEC 60268-16:2011 (ed. 4), male weightings | follows; needs the room's RT60 and volume. Not yet: auditory masking and the reception threshold (so very loud levels read slightly high), and ed. 5 (2020, corrected 2025-07): new male test spectrum with much less at 125 and 250 Hz; female weightings removed |
| Fill spacing (uncoupled) | Unity line where the −6 dB edges of neighbours meet: spacing = 2 sin(coverage / 2) × unity depth; limit line at twice the unity depth | McCarthy 3.10.5.6, 11.5.1 | checked against the book's own example: 90° gives 1.41 (book: 4.2 m at 3 m), 80° gives 1.29 (book: 1.25) |
| Summation zones | Two strongest hangs per seat at 1 kHz: over 10 dB apart isolation; else under 120° (a third of a cycle) coupling; past that within 4 dB combing, 4–10 dB transition | McCarthy 4.2.1 | follows (2.29), `summation_zones_1khz_pct` |
| Fill headroom | Per hang: smallest (rated max SPL − drive) over its elements; at a crossover the hang with 6 dB or more less runs out first | McCarthy 11.2.2 | estimate (2.29): uses the rated maximum, not the spectrum |
| Under-balcony delays | Clearance ratio (air height above the ears under the balcony, underside 0.5 m below the balcony floor, over its depth) × return ratio (main to last seat under it over main to balcony front): under 0.5 delays, 0.5–0.7 maybe, over 0.7 none | McCarthy 11.7.2 (statistical, about 100 halls) | follows (2.29), `balconies` |
| Temperature drift of a crossover | The acoustic offset changes about 1.75 % per 10 °C (5.6 °C = 1 %) | McCarthy 14.9.3; speed of sound after Cramer | follows (2.29), `drift_ms_per_10c` |
| Critical distance | Dc = 0.057 √(Q V / T) | Hopkins–Stryker with Sabine | estimate |
| First-order wall reflections | Image sources in a rectangular room box | | estimate; real rooms are not boxes |
| Room modes, reverberation | Rectangular box; Sabine and Eyring | Rossing, *The Science of Sound* | estimate (marked when the plan is not a rectangle) |
| Measured speaker response | Tracebook traces, power-averaged magnitude, phase from the averaged phasor, low-coherence bins weighted down | trace-book.org, credited per trace | only when a trace is chosen in the app |

Speaker data: the directivity, weight and size per model are planning values from the makers' data sheets (2.43: d&b Y8, Y12, AL60, AL90, Y7P, Y10P, E8, E6 added with their real dispersion, splay range and steps, weight and SPLmax, source and date per model; before 2.43 every model without its own entry fell back to one generic profile per type). A model can carry a measured polar table (horizontal and vertical, per 1/3 octave; `tools/lapis-polar.cjs` builds it from off-axis Smaart, REW or Open Sound Meter exports): the engine then uses the measured pattern instead of the fitted shape, as the product of the two planes. Status: checked against synthetic data (`tests/cases/pa-polar.cjs`); the makers' prediction software stays the reference for their systems. Makers' own balloon files inside their software (ArrayCalc, Soundvision, MAPP) are not read: their licences forbid it. The d&b KSL8, KSL12 and KSL-SUB frame geometry and weights were fitted on seven ArrayCalc 12 projects (weights within 10 kg per pick, pick hole within one hole).

### Alignment

After McCarthy ch. 14:

- A delay aligns a crossover: the place where two systems meet at equal level. No delay is added for precedence alone.
- Order: symmetric elements first, then systems by size. The system that covers the most people is the reference. Do not break a crossover that serves hundreds of seats to fix one that serves ten.
- Fills and delays: where two hangs meet within 3 dB of each other and of the loudest (the crossover), Lapis takes the median arrival-time difference over those seats. When the earlier hang is the smaller one (a fill to its main), it proposes that difference as its delay. Status: follows McCarthy Procedure 14.13 in the model; finish by measurement.
- No extra "Haas" delay on fills (McCarthy 14.4.6.1): it works only in the horizontal plane, for less than about 10 ms, and it adds combing and costs level. Use level for the image.
- Each fill aligns to its main first, and to stage sources only the systems nearest the stage (14.4.6, 14.4.6.2).
- Timing class of a crossover: offset in cycles at the band centre, under 6 tonal (comb teeth wider than 1/6 octave, EQ can help), 6 to 24 spatial, over 24 heard as echo (teeth narrower than 1/24 octave: only delay, aim or level help) (McCarthy 5.3.4). Lapis reports it at 1 kHz.
- Subs to tops: `lapis_pa` leads with one figure, **by path** (`sub_alignment.add_to_sub_delay_ms`): the difference in distance from the listening point (mid-depth of the audience) to the nearest sub and to the nearest top, divided by the speed of sound: the method of d&b TI 385 and McCarthy Procedures 14.9 and 14.14 (uncoupled version: measure at mid-depth to spread the error evenly). Beside it, as `model_estimate`, is the delay and polarity that sum best from half to twice the crossover in the model. The model knows the speakers' magnitude, not the phase of their crossover filters (unless measured traces are chosen), so its polarity and fine delay are an estimate: start from the path figure and finish by measurement.
- An uncoupled sub-to-top crossover cannot hold over a whole room: aim for a phase offset under 120° (3.3 ms at 100 Hz) where most people are. Flown subs belong close to their mains.

### System design and optimisation: McCarthy's rules (3rd ed., 2016)

Bob McCarthy, *Sound Systems: Design and Optimization*, 3rd ed. (Focal Press, 2016), read in full for this page. Section numbers are the book's. "In Lapis" says whether the engine applies the rule today; "not yet" rules are for people and assistants to apply by hand, and are on the Lapis task list.

**Summation zones** (4.2.1). Two copies of one signal, by level offset and phase offset:

| Zone | Condition | Effect | In Lapis |
|---|---|---|---|
| Coupling | phase offset under 120° | gain only, up to +6 dB | follows (complex sum) |
| Combing | over 120°, levels within 4 dB | ripple over 12 dB | share of seats (2.29) |
| Transition | over 120°, 4 to 10 dB apart | ripple 6 to 12 dB | share of seats (2.29) |
| Isolation | more than 10 dB apart | ripple under 6 dB, little gain | share of seats (2.29) |
| Cancellation | 120° to 180°; strong (over 6 dB) only within ±30° of 180° and matched levels | loss only | follows |

- Comb frequency F = 1 / time offset; coupling ends at F/3, first dip at F/2, first peak at F (4.2.1.7).
- A coupled line (no splay) couples without combing up to about 1 / (3 × displacement in s): 1 m (3 ms) → 110 Hz. Comb-free coverage is at most 60° / (displacement in wavelengths) (4.4.2.1). Hence: straight arrays suit subs; full-range arrays need splay and narrowing (third-order) boxes.
- Absorption: a reflection loses 10 log10(1 − α) dB (7.2.4).

**Speaker order** (4.3.5): first order 60–180° (about 6 dB down at 90° off), second 20–60° (12 dB), third 6–20° (18 dB). Forward aspect ratio FAR = 1 / sin(coverage / 2): 90° → 1.4, 40° → 2.9, 15° → 7.7, 7° → 16 (3.10.5.4, 8.3.6; the book's table matches within rounding). In Lapis for a single box with its own zones (2.29).

**Variance** (ch. 8–9). The design goal is minimum variance in level, spectrum (tilt), ripple and image. Coverage edge = −6 dB from on axis (ONAX → OFFAX). Lapis's "all seats within ±3 dB at 2 kHz" is that 6 dB window.

- Range ratio = farthest seat / nearest seat a speaker covers (2:1 = 6 dB). Above 2:1 a single box leaves heavy pink shift near it: add an array or a fill (8.2.2, 8.3.5, 9.6.2). In Lapis: reported per array (`range_ratio`), and a warning for a single box over 2:1 (2.29).
- Vertical coverage of a single box = angular spread × range ratio, aimed up from the middle toward the top seat in proportion (11.3.3–11.3.4): 50° spread at 2:1 needs 100°, aimed at the top seat. In Lapis (2.29).
- Horizontal coverage of a single box: FAR = depth / width at mid-depth (11.3.1). In Lapis for a box with its own zones (2.29).
- L/R mains: aim each through the middle of its half; inward aim trades a wall reflection for certain leakage from the other side (11.6.2.2). Variance between OFFAX, ONAX and XOVR LR over 6 dB → wider box or side / centre fills (11.6.2.3). Up-tilted boxes "smile" (aim rises off-centre), down-tilt "frowns": keep long-throw tilt small (11.6.2.1). Not yet.
- Array subdivision: one drive section per unit of range ratio, rounded up (2:1 → AB, 3:1 → ABC); more boxes in the upper sections (11.4.2–11.4.3). In Lapis: `drive_sections_at_least` (2.29).
- Level tapering on a straight line array does little; on subs even less (9.4.1.5, 10.1.1.3).

**Fills** (11.2.2, 11.5, 11.7).

- Power: a fill may be weaker by the range-ratio difference at the crossover, plus up to 6 dB when the fill is on axis and the main off axis there (front fill, centre fill); none for down, side, in fills and delays. Example: main 138 dB, 12 m against 3 m (12 dB) + 6 dB → a 120 dB fill will do. In Lapis as a headroom check at each crossover (2.29).
- Front fills: unity line at the first row; spacing from the lateral width; aim at head height at the limit-line depth; wide vertical is fine (11.7.1). Spacing: follows (fill lines).
- Under-balcony delays (11.7.2): clearance ratio (height / depth of the air under the balcony) × return ratio (main to last seat / main to balcony front). Under 50 %: delays; 50–70 %: maybe (directivity, reverb, speech favour delays); over 70 %: no. In Lapis (2.29).

**Subwoofers** (ch. 10, 11.9, 14.7).

- Power alley is the L/R coupling zone; it narrows with frequency. Delay steering bends the beam more at the top of the sub band than at the bottom (10.1.1.2).
- Cardioid arrays typically give over 20 dB front to back (10.2). Gradient: tune at the rear (delay the rear box to the front one's phase there, then reverse its polarity), Procedure 14.17. End-fire: tune in front; if the step between boxes exceeds 3 ms, reduce the spacing (14.19). Lapis: `lapis_sub_array`, follows.
- Flown subs belong near the mains (coupled, continuous image); centre flown or deck subs want cardioid; delayed subs must be cardioid (11.9).
- Main to sub: choose the crossover inside the overlap, each side −6 dB there, delay the earlier one until the phase matches, check the sum (Procedure 14.9; overlap version 14.10 with a 6 dB cut at the crossover).
- Subs on an aux cannot be measured by transfer function below about 150 Hz (14.9.9).

**Calibration order** (14.5). On each system alone: aim (ONAX, OFFAX, VTOP, VBOT, XOVR), level and solo EQ at ONAX, local treatment. Then combine: delay at XOVR, splay or spacing, combined EQ at ONAX. Symmetric pairs first, then by distance: ((A1 + A2) + (B1 + B2)) + C. The longest throw is the reference.

- Level: match each ONAX to ONAX A ("gold") (14.4.2). EQ: system EQ is for spectral variance between areas; it treats wide peaks (tonal zone), not narrow combing; above 120° phase offset combined EQ should not be used (14.4.5).
- Temperature: 5.6 °C changes every path by 1 %, so main-to-delay timing drifts by about 1 % of the path difference; humidity acts as an HF filter that grows with distance (14.9.3). In Lapis per crossover (2.29).

**Where prediction stops** (7.2.6). Best to worst accuracy: direct sound of one speaker; speaker-to-speaker summation; speaker-to-room (ray tracing); diffraction, diffusion, refraction, resonance and reverberation. Speaker choice, aim, array type and processing are decided on the direct field; fix EQ, fine aim and level on site. Phase-free or octave-resolution predictions hide combing and must not be used for summation. Lapis predicts direct field and summation with phase at 1/9 octave and treats the room statistically, in line with that order.

### Field practice: a system designer's rules for sport events (Soundtonix review, 25 Nov 2026)

Working rules from an experienced system designer, told while he reviewed the Sport Event Show and walked through his own d&b ArrayCalc designs for arena and stadium sport events (feedback session at Soundtonix, 25 Nov 2026; recording machine-transcribed, English parts only). Status **practice**: a rule of thumb from someone who builds these systems, not a published source. Where it meets a published rule, the published rule is named.

**Order of work**

1. Throw first: where the audience a box must cover starts and ends.
2. Then the kind of show. A sport event is announcements with a background DJ, not a concert: no need for 103 dB SPL. That sets the box size.
3. Then the rig points (trusses, raking beams). Production often cannot hang where the design wants it: take the closest possible point and make choices.
4. Pick the cabinet by coverage, build one array, then repeat it around the ring.
5. Iterate with the client: the first drawing is rough, from the client's drawings; the details take the time. Show what *can* be built next to what *should* be (for example one more box per hang) and let the client decide on money and rigging.

**Size for the show, not the maximum**

- Throw under about 25 m: a point source does it. His example: 3 × d&b AL90 (about 75 kg per hang) for a 22 m throw, "more than enough" for announcements and a DJ. A point source has no line-source elements, so it needs no array length for low-frequency coupling.
- A KSL hang (about 300 kg) gives far more level than announcements need and costs the client in weight, motors and money. Fewer, lighter cabinets is the goal.
- About 98 dB at 4 kHz is plenty for this use; check the limiter / gain reduction in ArrayCalc for headroom.
- One large central cluster instead of small hangs all round can work, but watch the summation zones with the rest of the ring (McCarthy 4.2.1). A cardioid KSL keeps 100 Hz far more contained, at about four times the weight.
- Box choice follows stock and rigging as much as physics: his main was GSL 12 deep (KSL wanted for a 45 m throw, GSL in stock). GSL is narrower horizontally than KSL, so the corners needed a small 6-deep outfill (about 80 kg). Ground fills (5 × Y8) shot only at the seats, never at the stage.

**Point-source ring layout**

- Match horizontal coverage to the block: a 40 × 110° box was too narrow, 60° too small horizontally, the 90° version fitted.
- d&b A-Series (AL60 / AL90, "augmented arrays"): passive 2-way, 2 × 10", up to 4 boxes grabbed together.
- Spacing from the −6 dB lines: too close gives too much low-end coupling, too wide leaves a gap. In his venue about 9.5–10 m between boxes, the centre box on zero. Same rule as McCarthy's uncoupled fill spacing (3.10.5.6, 11.5.1), which Lapis applies.
- Square venue corners: go diagonal; with a 90° box the −6 dB lines land in the right places. Corner placement: draw the shortest arc joining the last boxes of the two sides and put the corner box on it at 45°.
- Goal: the whole audience within about two colours (≈ 6 dB), the same window as Lapis's ±3 dB. Low end never throws as far as the high end, so judge per band.
- Energy on non-audience areas is waste.
- One box more per hang (3 → 4) gave a much better result: offer it to the client as an option.

**Delays**

- Fills and delays within 0–30 ms of the main are manageable; he aims for 25 ms or less. Over 30 ms people hear a slap-back. Compatible with McCarthy 14.4.6.1 (no extra Haas delay; level sets the image).

**ArrayCalc / ArrayProcessing**

- ArrayProcessing needs listening planes: it puts a calculation point about every 10 cm on each plane, per cabinet. No planes, nothing to optimise: the result "looks nice but is empty".
- It is not beam steering and does not fix wrong splay angles: get the angles right first.
- It brings low and high frequencies closer together over distance; it does not change the aim.
- Glory ↔ Power: he stays at 0 (best sound); full Glory sounds "robotic".
- Mark corridors and other non-audience areas so the processing does not optimise for them (d&b TI 385 avoidance zones).
- Amplifiers: 2 channels per hang (9 hangs → 18 channels on 4-channel amplifiers). Fly the amplifiers near the hangs to keep cable runs short.

**Drawing the venue**

- A symmetric venue is modelled symmetric: draw a quarter, copy it. Layers per ring, colours per layer.
- He draws venues by hand with lines in ArrayCalc (a large stadium with skyboxes and glass took about three days). DWG, Vectorworks and MVR imports bring millions of lines (every seat): slow and mostly useless. What matters are listening planes at ear height.

**Practice**

- Weight and rigging drive the design (KSL → GSL → smaller boxes as limits came in); in-house stock decides some choices.
- When the client refuses front fills for a VIP area (a royal box in his case), fight for a dedicated speaker there.
- Design is choosing the right compromises. Knowing every cabinet lets an experienced designer size a first proposal from a drawing in minutes.

In Lapis: spacing, summation zones and the ±3 dB window are applied (see above). Not yet: sizing by show type (speech/DJ against concert SPL), a lightweight point-source option per hang, and a "can build / should build" comparison. Apply them by hand.

### Venue from a drawing

- Floor of a seated listener: the step or deck nearest to 0.42 m under the seat pan, within reach of the feet (status: estimate for the 0.42 m, which only chooses between steps; the height itself is the drawing's). The listener stands over the middle of the pan; the ear is ArrayCalc's listener height (1.2 m seated) above that floor.
- Rows to planes: least number of planes, each row within the tolerance in height (3 / 6 / 12 cm); checked seat by seat and on made-up venues with known heights (`tests/cases/cad-venue-unit.cjs`).
- The surface (`cad-surface.js`): the upward faces of the drawing on a 5 cm grid; what can be reached on foot (steps up to 0.65 m) from the seats and the stage is the venue's floor. Wide level parts (8 m² cores) get their own height; a stand its rake, as far as its treads lie within one riser of it; level treads without seats that rise evenly a rake of their own; ramps their slope. Borders traced once and straightened with fitted lines (they move at most 10 cm where the height changes across them, up to 35 cm where both sides have the same height); the parts are cut along their level lines into ArrayCalc's plane form. Checked: on a made-up venue with known heights (`tests/cases/cad-surface-unit.cjs`) every place is covered and within 10 cm; on the Sport Event arena DWG (3,846 m²), from the exported .dbpr alone: 99.8 % covered, cracks between planes 1.3 m² in all, every flat part exact, the treads of stands within one riser (98.4 % within 25 cm), seats median 1 mm. ArrayCalc 13.2.2 opened and saved those 237 planes unchanged (9 Dec 2026). Status: the 10 cm and the riser rule follow d&b's practice; recesses under about 0.5 m² are left out on *Standard*.
- ArrayCalc's plane form (level, parallel front and back edges; origin in the middle of the front edge): seen in projects saved by ArrayCalc 12 and 13. Checked: 47 planes of this form came back from ArrayCalc 13 unchanged (8 Dec 2026); planes of another form came back bent. Files written by Lapis, opened and saved in ArrayCalc 13.2.2 (8 Dec 2026): 40 planes of an arena read from its DWG and 2 curved planes, all unchanged (largest difference 1e-13).

### ArrayCalc project export (`lapis_arraycalc`, 2.25)

The design goes into a copy of an ArrayCalc 12 project of the user's own; every cabinet, flying frame and amplifier row is copied from a project of the user's that already holds the model, so nothing about ArrayCalc's internal identifiers is guessed. Geometry as ArrayCalc keeps it, read from those projects: the next box hangs one hinge step L along the upper box's angle (KSL 0.3322 m, V 0.3105 m, read off ArrayCalc's own chains, exact to 0.1 mm); the first box sits at a fixed offset in the frame's axes (KSL 0.016 m forward, 0.1745 m down); the picks at `origin − (position − c0) cos a − h0 sin a` along the aim, c0 and h0 fitted on every frame of that kind in the donor (KSL: c0 = 0.035, h0 = −0.035 m). Amplifiers follow the donor's cabinets-per-amplifier pattern, Remote IDs one after the other, unused channels kept as ArrayCalc keeps them. Status: the Sport Event Show written into a copy of the ArrayCalc project the user built by hand from the build sheet lands every box within 2.4 cm (the user rounded the frame heights to 5 cm), with the same picks, single pick hole, 71 amplifiers, Remote IDs and unused channels (`tests/cases/zacexport.cjs`), and reads back through the 2.15 importer into the same design. ArrayCalc itself opened a project made this way by hand on 11 Nov 2026; a file written by this tool still waits for that check.

### Ground sub arrays (`lapis_sub_array`)

Gradient and end-fire pairs, end-fire lines, four-unit clusters, delay arcs: spacing and delay rules after Olson 1973 (gradient sources); Hill, Hawksford, Rosenthal and Gand, AES 128th Convention paper 7971 (2010); Hill, AES conference paper P1.2 (2017); Christian, AES 127th paper 7827 (2009); Verbinnen, AES 120th paper 6785 (2006). Quarter-wavelength spacing and delay at the design frequency; the pattern holds about an octave around it. Status: checked against the papers' formulas in `tests/cases/pa-subarray.cjs`; not compared with ArrayCalc's SUB array tab.

### Stage mics: bleed and noise floor (2.29)

Per mic channel of the input list (`stage_mics`, PA tab card). Each source radiates a typical level at 1 m (drum kit 110, bass or guitar amp 104–105, brass 100, voice 80, speech 66 dB SPL) and its mic sits at a typical distance (5 cm for a vocal, 8 cm in a kit); sources stand at their stage position on a nominal 12 × 6 m stage (scaled to a stage zone when the PA design has one), one radiator per position and kind; inverse square between them; other sources arrive from 90° and the PA from 180° (rejection by pattern: cardioid −6 / −20 dB, supercardioid −9 / −12, hypercardioid −12 / −8, omni 0). The PA on stage is the show level plus the quiet zone's level relative to the audience. Noise floor: preamp EIN −128 dBu (A-weighted) plus the mic's self-noise (typical by type) at the starting gain, 0 dBFS = +22 dBu. Status: **estimate** (typical values; monitors not counted). Under 10 dB clean is hard to keep clean.

### Metering: resonance analyser and prediction check (2.33)

Traces come from Smaart's text export (Export ASCII), REW or Open Sound Meter and are kept on a 1/48-octave grid (power average per cell). **Resonance analyser** (`metering-engine.js`): the trend is a running median over two octaves; a peak is the highest point within ±1/12 octave, at least the chosen threshold above the trend, with Q = f0 / (−3 dB bandwidth) of 2 or more; ring time T60 ≈ 2.2 Q / f0 (a second-order resonance, τ = Q / (π f0); Everest, *Master Handbook of Acoustics*, ch. 13). Matched to the room's predicted modes (pa-venue.js) within 4 % or 1.5 Hz; below the Schroeder frequency the region is modal. A peak with a cancellation deeper than itself within an octave on both sides is the top of a comb filter, not a resonance, and gets no cut. A peak found at two or more microphone positions (within 3 %) is common; a cut is offered for common peaks only (McCarthy, *Sound Systems: Design and Optimization*, ch. 14: equalise what the area shares), never deeper than the peak or 8 dB; dips are never boosted. **Prediction check:** third-octave bands of the measurement (points with coherence under 0.5 left out) against `pointResponse` at the microphone (direct sound and floor), after one offset (the median difference 250 Hz–4 kHz, since a transfer function has no absolute level); ±3 dB counts as a match, bands below 1.2 × the Schroeder frequency are shown, not scored; a tilt above 1 kHz is the least-squares slope of the difference per octave. **Arrival time:** the loudest hang at the microphone (energy at 1 kHz), its earliest element within 6 dB of its strongest, path / c plus the hang's delay; against the delay Smaart's delay finder reports, the median difference over all positions is the system's latency, and what is left at one position (over 0.5 ms flagged) is its placement or a delay setting. Status: **follows** the cited methods; thresholds are working choices, not from a standard.

### Rigging

Weight per hang = cabinets + frame + 30 kg of cable. A sub column whose bottom is within 0.25 m of the floor stands on the ground: no motor, no frame (2.29). A two-point hang balances when both picks carry at least 5 %; "per motor" is the heavier pick. Load in per cent is against the motor's working load limit you set. **A first look only: the rigger and the maker's software decide.**

### Level and hearing

The coverage map is relative. The level figures scale it: you set the show level (LAeq at the mix position or the median seat) and a programme spectrum; Lapis gives dB(A) and dB(C) per seat.

- Loudness per band: ISO 226:2003 equal-loudness contours. ISO 226:2023 has replaced it; the change is small (tenths of a dB). To update.
- Netherlands: Vierde convenant preventie gehoorschade versterkte muziek (2024–2027, Staatscourant 2024 nr. 3787): 103 dB(A) LAeq,15 min; for audiences up to 13 years 91 dB(A), 14 and 15 years 96 dB(A) (limits `nl91`, `nl96` since 2.29). Gezondheidsraad advice (2022): 100 dB(A).
- WHO Global standard for safe listening venues and events (2022): 100 dB LAeq,15 min.
- Germany: DIN 15905-5 (2007, revised 2022): 99 dB(A) as LAeq over 30 minutes at the loudest place open to the audience, and 135 dB LCpeak (the peak is not modelled). Source: the standard's contents page (din.de) and venue leaflets that quote it.
- Switzerland: V-NISSG (2019): the hourly level LAeq,1h may not pass 100 dB(A); events are classed by their highest hourly level (93 to 96, 96 to 100) with duties per class (notice, information, free ear plugs, a quiet zone and a record above 96 dB(A) for more than three hours); 125 dB(A) LAFmax at any moment. Source: bag.admin.ch, "Schall: Anforderungen V-NISSG".
- France: décret 2017-1244: 102 dB(A) and 118 dB(C) as LAeq / LCeq over 15 minutes anywhere the public can be (94 and 104 for events meant for children up to six). Lapis checks both figures at the loudest seat. Source: the decree (Journal officiel, 9 Aug 2017) and the regional health agencies' summaries.
- Belgium, Flanders: VLAREM II: three classes, up to 85 dB(A) LAeq,15 min, up to 95 dB(A) LAeq,15 min, and up to 100 dB(A) LAeq,60 min with the municipality's permission; above 100 is not allowed. Source: omgeving.vlaanderen.be, "Geluidsnormen voor muziekactiviteiten". Lapis judges it at the mix position: check your permit for the measuring place.
- The averaging time differs per rule (15, 30 or 60 minutes). The model has one show level: enter the level you will hold over that time.
- Crew: EU Directive 2003/10/EC, 80 / 85 / 87 dB(A) LEX,8h, 3 dB exchange rate.

Check the rule in force for your country and event: limits change.

## Wireless (`lapis_rf_plan`)

- **Where new frequencies go**: microphones are searched from the bottom of their tuning range, in-ear transmitters from the top, and a place within 4 MHz of the other group is passed over while another exists (RF Venue, "Successfully running mics and ears together"; the same advice in ProSoundWeb: mics at one end, ears at the other, at least 4 MHz between, more is better). A carrier also stays 100 kHz inside the edges of the licence-free ranges, half of a 200 kHz channel. Status: follows, as preferences: when the ranges are too full, spacing and intermodulation alone decide and the answer says how close the groups sit.
- **Carrier spacing**: no two transmitters closer than the spacing set (350 kHz by default).
- **Intermodulation**: third-order products of two transmitters (2·f1 − f2) and of three (f1 + f2 − f3), optionally fifth order (3·f1 − 2·f2), each kept clear of every carrier by its guard band (100 / 50 / 50 kHz by default). The makers' coordination programs work with their own per-model figures: theirs decide for a tight plan.
- **Licence-free ranges, Netherlands**: 470–556, 558–564, 566–572, 574–580, 582–588, 590–596, 598–604 and 614–694 MHz (RDI). Other countries: not in Lapis yet; set "No region check" and use the national regulator's table.
- **TV channels at a Dutch location**: from RDI's transmitter list (DVB-T2 sites with channel, power and height) plus German and Belgian border masts; reach estimated from power and height. Status: estimate. Confirm on microfoonbanden.nl and with a scan.

A plan from these rules is a calculation. It knows nothing of the air on the day.

## Starting gain

Per channel: microphone sensitivity (maker's figure, or typical for the type) plus a typical level of the source, aimed at −15 dBFS at the preamp. Status: estimate, a starting point for line check.

## Channel presets (Inputs › Channel presets, 2.40)

Starting points per instrument (37), in `src/js/eq-presets.js`; every value carries its source in the file and as a tooltip in the table.

- **EQ** from four practice guides: Staniulis, *The Ultimate EQ Cheat Sheet for Every Common Instrument* (Sonicbids, 2015); Abletunes, *EQ Cheat Sheet for Over 20+ Instruments*; Hyperbits, *The EQ Cheat Sheet for 30+ Instruments* (2026); insub, *ReaEQ Presets for Instruments* (Cockos forums, 2018). The guides name ranges, not settings, so Lapis reads them the same way every time: a band at the geometric centre of the range (√(lo·hi)); a problem range (mud, boom, ring, honk, squawk, bark, reed noise, resonance) is a cut of 2–4 dB at Q 2 (3–4 where a guide says narrow), after Abletunes' "3-4 dB cuts" and Staniulis' three cuts to every boost; a character range (body, attack, presence, clarity) a boost of 1–2 dB at Q 1–1.5 (Abletunes: "moderate 2-3 dB boosts"); air a wide band (Q 0.7) because not every desk takes a shelf from Lapis. High-pass: the frequency the guides give (their lower value), never above the instrument's lowest note (the ReaEQ rule); a low-pass only where a guide gives one (cello, 15 kHz).
- **Compressor ratio, attack and release** from: Dummies (*Dynamic Music Compression Settings for Stringed Instruments* and *… for Horns, Piano, and Percussion*), the PreSonus BlueMax presets (as listed by Sharefaith, 2016), Mike Senior (*Compression: Fashion The Drum Sound You Want*, SOS 2017), Neil Rogers (*Drum Compression*, SOS 2022: snare 5:1, up to 4–5 dB), Sound On Sound's vocal Q&A (attack 1–3 ms, release 250–350 ms) and Casey Campbell (ProSoundWeb: kick attack 15–20 ms; start with 3–4 dB of gain reduction). Where they give a range, Lapis takes the lower ratio. No compressor where none of them gives one (hi-hat, woodwinds, organ, playback, electronic kicks).
- **Compressor threshold from autogain.** The sources' thresholds are numbers on their own units and mean nothing on a desk. After autogain each channel's average (RMS of the moments with signal) is in a known window (default −18 … −12 dBFS) and its peaks are under the ceiling (−3 dBFS); Listen measured both. Lapis sets the threshold where the loudest peaks get the gain reduction above: with ratio r and reduction R on a peak P, threshold = P − R ÷ (1 − 1/r) (a peak T + x over the threshold comes out at T + x/r, so R = x(1 − 1/r)). Kept between 10 dB under the average and 1 dB under the peak, rounded to 0.5 dB. Without a measurement: the window's middle plus a typical crest factor (iZotope, *What is crest factor?*: unprocessed drums 16–18 dB, a legato string quartet 6–8 dB; 12 dB for voices and other instruments is Lapis's own, between the two), never above the ceiling. The level after autogain assumes the suggested gains were pushed.
- **Release in time with the song:** 60 000 ÷ BPM is a quarter note in ms, halved or doubled for the other values (Sage Audio, *Use Your Compressor Musically*). Without a chosen note value Lapis takes the straight value (1/2 … 1/32) closest on a log scale to the preset's own release, so each instrument keeps its character: at 120 BPM the kick's 200 ms becomes an eighth note (250 ms), the acoustic guitar's 400 ms a quarter (500 ms). Dotted and triplet values only when chosen; kept inside 5 … 4000 ms.
- **Gate:** opens a fixed distance under the channel's average (kick 25 dB, snare 23, toms 25: Lapis's 2.11 values, set for the −15 dBFS middle).

Status: follows (practice guides, not measurements). They are where to start listening, not a mix.

## Documents

The system diagram, input and output lists follow the USITT / TSDCA Sound Documentation Recommendations (April 2022).

## Not verified yet

Channel and bus counts of some consoles (Midas PRO, HD96, Soundcraft Vi, SSL System T, dLive surfaces), some stage-rack card options, most amplifier ratios outside d&b's own pairings, several wireless systems. The library marks each (`verified: false`); `lapis_overview` names the ones a show uses.

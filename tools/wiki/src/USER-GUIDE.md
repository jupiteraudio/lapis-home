# Lapis · User guide

Lapis plans and documents a live-sound system and talks to the desk: from the rider to input and output lists,
desks and stage racks, the network, RF, equipment and a USITT system diagram, to names, colours and 48V on the desk.

## What you get

- **lapis.html**: the app. Open it in Chrome or Edge (Safari works for planning; Chrome is best for the desk link).
  Everything you make is saved in that browser on this computer. Save show files to keep or share them.
- **Lapis Bridge** (`lapis-bridge-…` for Windows, macOS or Linux): starts Lapis and lets it reach desks, network
  devices and LiveProfessor. Lapis is built into it.

## Starting Lapis

Start **Lapis Bridge**. It opens Lapis in your browser by itself, already paired, at `http://127.0.0.1:52400/`.
Bookmark that address. (You can also open `lapis.html` directly: then enter the pairing code in the Bridge panel.)

- **macOS**, first time: unzip, then in Terminal type `chmod +x `, drag the file in, Enter; then drag the file in
  again and press Enter to start it. If macOS blocks it: System Settings › Privacy & Security › Open Anyway. Allow
  **Local Network** for Terminal there as well.
- **Windows**, first time: double-click; at "Windows protected your PC" choose More info › Run anyway.
- Options: `--key 1234` keeps the same pairing code, `--port 52500` uses another port, `--share-port 52411` moves the crew link, `--no-open` does not open the
  browser, `--verbose` prints every message to and from devices.

## The Bridge panel

The **Bridge** button at the top right shows the state (green: connected, amber: pairing code needed, red: not
running) and opens the panel: pairing code and port, **Read-only** (scan and monitor, but send nothing to devices),
**Allow 48V changes**, **Allow desk snapshots** (DiGiCo, Yamaha, dLive, Avantis, SQ), **Allow gain changes**, **Allow receiver changes**, **Allow patch changes** (all off until you switch them on), **Scan network**, the vendor list, what the bridge can do, and a live activity log (it also lists the assistant's requests, not their content), and **ChatGPT and other web assistants** (2.26, off until you switch it on; see The terminal and the assistant). **Stop the
bridge** ends it.

The bridge only listens on this computer (except the crew link, when you switch it on: see below), only talks to private network addresses (plus, when you choose an
assistant, that one AI service), and only sends what Lapis shows you first.

## The tabs

**Production**
- *Rider*: paste or open a rider; Lapis reads the input list, mics and the consoles named, and scores the show against it.
- *Metadata*: show details (with the date of the show), the **day schedule**, your details, files and backup, advance sheet, revisions, share file, and the **crew link**.
- *Tour*: the days of the tour (shows, travel, days off, rehearsals) with venues, times, hotels and contacts.

**Infrastructure**
- *Desks & racks*: FOH console, stage racks (any number), monitor desk, Waves SoundGrid, LiveProfessor, and what the
  console can run (every rack rated, with the maximum per console). Festival mode. **Card / network inputs** and
  **outputs** add channels from option cards or the network (Dante, MADI, Waves), after the rack and local channels.
  Modular racks (DiGiCo SD-Rack, SD-MiNi, SD-Nano, DiGiRack, the D-Rack and D2-Rack option slots) have a **Cards**
  panel under the rack: see *Modular racks: cards* below.
- *PA design*: the loudspeaker system on the venue plan: arrays, flown subs and fills, auto-splay from the rake,
  coverage per phase (one fixed rig, a preset per phase), spill on areas that must stay quiet, an STI estimate and the
  rigging loads. **Send to Outputs** puts the hangs on the Outputs tab.
- *Network*: every device between desks and racks (interfaces, bridges, switches, routers, computers), routes, IP plan,
  cabling and topology. **Scan network** finds and identifies devices; **Find connections** works out the cabling;
  monitoring shows switch ports and UPS state live.
- *RF*: wireless channels, intermodulation and spacing checks, time on air, and the location check for the
  Netherlands (with German and Belgian border transmitters).
  Outside the Netherlands: under **Coordination rules** set Region to **Own ranges** and type the ranges you may use
  ("470-694, 823-832", from the national regulator's table or your licence). The checks, **Suggest** and the print follow
  them. Lapis has a table for the Netherlands only; rules differ per country (free use, registration, a temporary
  authorisation), so check with the regulator.

- *RF*, where new frequencies go: **Suggest** places microphones from the bottom of their range and in-ear transmitters from the top, keeps at
  least 4 MHz between the two groups and stays 100 kHz inside the edges of the licence-free ranges, where the ranges allow.
- *PA design* › level: the limit list also has Germany (DIN 15905-5), Switzerland (V-NISSG), France (décret 2017-1244, with its dB(C)
  limit) and Flanders (VLAREM). Check the rule in force where the show is.
- *Review* (assistant-made shows): where the assistant said where a value comes from, that line is under the value; stand-ins and
  values it was not sure of come first.

**Documentation**
- *Inputs*, *Outputs*: lists with presets, monitor mixes, stage positions and looms. Inputs › **Stage plot**: a plan of the stage drawn from the stage positions, one block per position with its channels, wedges and in-ear mixes at the position named in their use; drag a position to where it stands (or select it and use the arrow keys), **Print stage plot** for the page. Inputs › **Patch & names**: the
  socket of every channel, alternative sources and desk names. Outputs: the amp per row, and **Buses and FX**.
- *Equipment*: everything to bring (by **phase** and **supplier**), other equipment (video, comms …), racks and patch panels, the cable call, tie
  lines, power per location, quote and pick list. Outputs also has the **amp patch** and **personal monitoring**;
  Network has **networks / VLANs** and **switch port maps**; RF has **batteries, chargers and antennas** and
  **receivers** (push frequencies to Shure).
- *Diagram*: USITT system diagram built from the lists and the network, editable.

**Desk** · *Console*: read the desk, compare with your lists, push names, colours and (X32 / M32, X Air, DiGiCo) 48V,
undo. On a DiGiCo also the desk's snapshots: list, recall, next and previous.
*Mixer*, *Routing*, *Effects*, *Desk setup*, *Recorder* (X32 / M32, WING, Yamaha DM7 / DM5 / DM3 / RIVAGE PM today): every parameter of the desk, read from it and
sent to it (Yamaha: sent only); see **X32 / M32: every parameter**, **WING: every parameter** and **Yamaha: every OSC parameter** below.
**Show** · *Live*: QLab show control (with main and backup), the show log, wireless status and the line check; on a
festival system show also the **changeover** clock.
*Snapshots*: the show's scenes with their DCA assignments, MIDI recall, triggers, cast plot and checks; follows and
recalls the desk. *Show control*: show-control devices, MIDI targets, timecode and GPIO.
**Data** · *Library*: all gear Lapis knows; add your own, with day rates and power figures.


2.29: the live channel tiles use a dBFS meter law (−20 dBFS at half height, the top quarter for the last 8 dB) with
marks at −18 and −6 dBFS, amber above −18, red above −6 and a red cap for 3 s after 0 dBFS. Pushing names to an X32 /
M32 never sends colour Off for a named channel: a source no instrument family matches goes White.

## Connecting a desk

1. Put this computer on the desk's network.
2. Network › **Scan network**, then **Use as FOH desk** on the desk that appears: the desk model and address are
   filled in and the Console tab connects.
3. Console › **Read desk**. Untick what you do not want to change, then **Push selected**. **Undo last push**
   restores the desk.

48V is never ticked for you: tick "change" per channel, then confirm a second time. Check ribbon mics and
unbalanced sources first. Faders, mutes and gain are never touched.

## Waves eMotion LV1 (2.39, beta)

Lapis reaches an LV1 in two ways; choose on the Console tab under **Link**.

**Remote link (default).** Lapis talks to the LV1 the way Waves' MyFOH app does (OSC over TCP on the normal network
port). It reads and sends channel names (16 characters), sets 48V and preamp gain (each only when the Bridge panel allows
it, after a confirmation), lists the desk's scenes, recalls them, steps next / previous and follows the scene the desk is
on. Colours cannot be set from outside. Waves does not publish this link: Lapis follows the open-source Bitfocus Companion
LV1 module, whose authors checked it on LV1 v16.5 and v17.6. Until it has been checked on your desk, treat it as beta.

1. Cable the LV1's **normal network port** (not the SoundGrid port) to this computer's network. Type the LV1's address in
   Console › Desk IP address.
2. Start the Bridge. It finds the LV1 by the desk's own announcement (multicast 225.1.1.1, UDP 13337): a firewall on this
   computer must let that in. The desk's port changes with the mixer mode; Lapis looks it up on every new link.
3. Console › **Read desk**. On the LV1, Lapis shows up as a remote device named Lapis, next to any MyFOH / MyMon.
4. Push names as on any other desk. 48V: the LV1 only reports it when it changes, so a channel nobody touched since Lapis
   connected shows "unknown" until you set it.
5. Snapshots › Import › **Take the list from the LV1** fills the scene list (scene 1 is the desk's first scene). Bridge
   panel: **Allow desk snapshots**, then Arm recall.

**rtpMIDI (scenes only).** As in 2.38: Lapis recalls scenes by MIDI program change and follows the scene the desk is on.
Use it when the remote link is not available (an older LV1, a network that blocks multicast).

1. On the LV1 (Classic: **Setup › Admin**, then the cogwheel for the advanced mode) open **rtpMIDI**: enable a session on
   port **5004** and let this computer connect.
2. In the LV1's **MIDI** control panel turn on **Follow Program Change** (recall from Lapis) and **Generate Program Change**
   (Follow the desk), on one MIDI channel.
3. Snapshots tab: MIDI **program change**, the same channel. Scene 1 is program 0. If every recall lands one scene off,
   tell us: the Bridge can count from 1 instead.

For mixing from the floor, Waves' own MyFOH / MixTwin apps use the same normal network port through a Wi-Fi router; keep
that network apart from SoundGrid.

## DiGiCo SD and Quantum (e.g. Quantum 225)

A DiGiCo only answers a computer it has been told about, so set the desk up once:

1. Open **External Control**: **System › External Control** (on older SD software: **Master screen › Setup ›
   External Control**). Switch it on with the button at the top. Note the
   **Local IP Address** at the bottom of the panel and type it in Console › Desk IP address.
2. **Add Device › DiGiCo Pad**, name it Lapis, IP address = this computer's address on the desk network (the Console
   tab shows it once the bridge is connected). Ports **Send 52401**, **Receive 52402**, then tick **Enable**. Name,
   address and ports can only be changed while the entry is not enabled. Other numbers work too: type the same ones
   in Console › Desk Rcv and Desk Send.
3. Under **Commands Allowed**, **Load** (bottom right) the command set for the desk: **ipad_q3** on a Quantum (225, 338, 5, 7, 852); the
   **SD8 / SD9 / SD11** set on those desks (named iPadv2sd8-9-11-12 on recent software); the **SD5 / SD7 / SD10**
   set on those. Load one set only; if unsure, Clear All and load again. Without it the desk ignores every command.
4. Console › **Identify desk** shows the console name, the session and the number of input channels.

**Buses and groups (2.39).** Fill Outputs › Buses and FX with numbered groups, auxes, matrices and VCAs (control groups);
for each group list its inputs (1-10, Drums, VOX 1). Console › *Buses and groups on the desk*: **Read desk buses**, then
**Push**. Names go up to 12 characters. The group routing is read back from the desk: anything it doesn't confirm is listed
so you can route it by hand. Control group membership has no remote message on a DiGiCo: assign those on the desk.

If the desk doesn't answer (Console › *It doesn't answer* lists the same):
- An SD needs console software **V685 or later** with the **External Control** option installed; on older desks
  it comes from a DiGiCo distributor. Without it the panel is missing or stays off.
- With older SD software only **one DiGiCo Pad entry can be enabled at a time**: untick the iPad's entry while Lapis
  works.
- Connect the computer to the desk's own Ethernet port (or its switch) with a fixed address in the desk's subnet. SD
  desks ship with subnet mask **255.255.0.0**, the SD7 and Quantum with 255.255.255.0. A Local IP Address of 127.0.0.1
  means the desk sees no network.
- The desk's Send is the port Lapis listens on; its Receive is the port Lapis sends to.
- The desk answers by sending to the computer: allow incoming connections for the Lapis bridge in the macOS firewall.

Lapis reads and pushes channel names and 48V (on the channel's main input). DiGiCo has no channel colours over OSC,
so the Colour column is hidden for these desks.

**Desk report** (Console tab): **Read everything from the desk** reads, read-only, what External Control tells:
the console name, session file and counts; per input the preamp gain, pad and 48V (main and alternate input),
polarity, trim, delay, high- and low-pass filters, EQ, gate, compressor, inserts, fader, mute and pan; per aux, group
and matrix output the name, trim, polarity, delay, filters, EQ, compressor, inserts, fader and mute; control groups,
graphic EQs, multis, snapshots, macros and presets. Names and 48V that differ from the Inputs tab are marked. The
report is saved with the show (per desk) and downloads as JSON or CSV. Each parameter is first tried on one channel;
what the desk's command set doesn't answer is listed under *Not available*. External Control does not tell the
software version, firmware, I/O racks, Optocore loop, sample rate or Waves: Network › Scan lists the devices on the
desk network instead.

**Import into Lapis** (Desk report): a dialog asks what to take over from the report and shows, per option, how many
values change and a few examples before anything is written. Nothing is sent to the desk.

| Option | Goes to |
|---|---|
| Channel names (*Only empty names* or *The desk wins*) | Inputs: the Desk name column |
| Sources for empty channels | Inputs: Instrument, for channels with nothing in Lapis |
| 48V | Inputs: 48V (only from the desk that owns the preamps) |
| Preamp gain | Inputs: Gain (the alternate input's when the channel uses it) |
| Processing summary in Remarks (off by default) | Inputs: Remarks, one "Desk: …" line after your own text, replaced on the next import |
| Aux, group and matrix names | Outputs › Buses and FX, which also names the output sources |
| Output rows for named auxes and matrices (off by default) | Outputs: one row each, rack output and speaker still to fill |
| Snapshot list | Snapshots: added, or renamed when they came from this desk before; DCA assignments and notes stay |
| Control groups as DCAs | Snapshots: the number of DCA columns and their names |
| Production name from the session | Show details, only when the production has no name yet |

Desk default names such as "Aux 3" or "VCA 2" are skipped. Channels above what Lapis plans for the console are left
out, with a warning. Faders, mutes, pans, graphic EQs, multis, macros and presets stay in the report. The import is
written in the show log, and **Undo import** puts back everything it changed. On the monitor desk, channels follow the
monitor patch.

**Snapshots on the desk** (Console tab): **Load list** shows every snapshot with its number and marks the current one.
Recall, **Next** and **Previous** work only when **Allow desk snapshots** is on in the Bridge panel, and you confirm
each one: a recall changes everything in the snapshot's scope, as when you press Go on the desk.

The DiGiCo driver is in beta: it follows DiGiCo's iPad command set and is tested against Lapis's pretend Quantum 225.
Try it on the desk before a show.

## QLab (show control)

Live › **Show control · QLab** runs the show's sound cues from Lapis: QLab 4 or 5 on this computer or on another computer
on the network (Network › Scan finds QLab computers too: **Add QLab**).

1. **Add QLab**, choose *This computer* or *Another computer* (its address), then **Connect**. Pick the workspace.
2. QLab 5 workspaces can have a passcode (QLab: Workspace Settings › Network › OSC Access). Type it in the passcode
   field: a passcode with *view* shows the cues, one with *control* also lets Lapis GO. The passcode stays in this
   browser, never in the show file.
3. Lapis shows the cue standing by on the **GO** button, what is playing, and the cue list with the playhead, live.
4. Tick **Arm** to control: GO, Previous / Next (the playhead), **Standby** on any cue, Pause, Resume, Stop, Panic,
   Reset. With the card focused, **Space** is GO and **Esc** is Panic, as in QLab. Unticked, nothing is sent.
5. **Import cue sheet** copies every cue with its notes, timing, file and continue mode into the show; **Print cue
   sheet** prints it with your show header. The assistant can read it and answer questions about it.

6. **Main and backup**: on the backup machine choose *Backup of …*. Both cards then show whether they stand by on
   the same cue, and say so in red when they are out of step. Tick **follows the main** and every GO, standby, stop
   or panic on the armed main is sent to the backup too (standby by cue number).

Lapis only writes into the QLab workspace when you ask it to make trigger cues on the Snapshots tab (that needs a
passcode with edit access). Read-only mode in the Bridge panel blocks every QLab command. The terminal's Bridge view
logs every GO and every playhead move with the time. Each QLab is also a device on the
Network tab and in the diagram (a playback computer): add its audio route there, e.g. QLab → Dante → FOH.

## Snapshots (theatre scenes)

Show › **Snapshots** gives an overview of every scene in a theatre show: which character or group is on which DCA,
what changes from the scene before, and how each scene is recalled.

1. **Import…** and paste the DCA sheet from Excel or Numbers (or a CSV). Lapis finds the scene number, the name, the
   MIDI columns and the DCA columns, skips a title row and a 1…n row under the DCA headers, and ignores empty scenes.
   The preview says what it found before you import. **Take the list from the DiGiCo** and **Make scenes from the
   QLab cue sheet** start a list from the desk's snapshots or the imported cue sheet.
2. Set the MIDI channel and the mode: *dLive* (scene = bank × 128 + program + 1), *Program change* or *None*. Each
   scene shows its MIDI recall.
3. The **Scene list** shows each scene, the DCAs that changed (highlighted) and the change as +name / −name. Labels
   that sit on the same DCA in nearly every scene (ensemble, band, reverbs) are recognised as fixed groups and dimmed.
   Songs get ♪, a break row (PAUZE) is shown as a break. Click any cell to edit; **Add scene** copies the last scene.
4. The **Cast plot** lists every character with the actor, mic channel, hot spare, pack and mic placement, the number
   of scenes and its DCA per scene. Type the channel, or leave it empty: Lapis then uses the actor's other character,
   or the input whose name holds the character (in grey; **Fill channels from Inputs** writes them in). The spare is a
   channel you type, or the B source of the mic channel. **Add a character** for a role that is not on a DCA (a role
   the ensemble doubles). Give two characters the same actor and they share the pack (role doubling).
   **Print cast & mics** prints the list for the RF and dressing-room crew.
5. **Checks** flags duplicate or falling scene numbers, a character on two DCAs in one scene, names that look like
   typos of each other (Megan / Meghan), characters with no input, QLab cues that are not in the cue sheet, an actor
   who plays two characters in the same scene, and one mic channel on two actors in the same scene.
6. Put a QLab cue number on a scene and the scene of the cue standing by is marked live while QLab runs.
7. **Trigger columns**: every MIDI target with program change or note on (Show control tab: Waves, LiveProfessor,
   lighting) gets a column; type the program or note number per scene.
8. **Make QLab cues** writes one numbered cue per scene into QLab (S5, S10 …): MIDI cues that recall the scene on
   the desk (dLive: bank select, then program change) and fire its triggers, on auto-continue so one GO sends them
   all. Select in QLab where they belong first; Lapis shows every cue before writing and needs a passcode with edit
   access. The scenes get the cue numbers, so the tab follows QLab. Check one cue in QLab (MIDI patch, channel,
   program) before the first show.
9. **Follow the desk** marks the scene the desk is on: dLive and Avantis over MIDI TCP (the desk's MIDI channel is
   the Snapshots MIDI channel), DiGiCo over OSC. **Arm recall** puts a ▶ on every scene to recall it on the desk; the
   bridge only does that when *Allow desk snapshots* is on. A DiGiCo recalls by its own snapshot list: take the list
   from the desk first.
10. **Export CSV**, **Export Chataigne** (a Chataigne project with one action per scene: its QLab cue and its MIDI; choose the MIDI port in Chataigne after opening it) and **Print** (landscape, with the fixed groups listed once).

The assistant can read and change the scene list.

## Stereo pairs on odd channels

A stereo source is two neighbouring channels named alike with L and R ("Keys L" / "Keys R", "OH Left" / "OH Right";
the desk name counts when the source has none). Lapis keeps the L on the odd channel, so a pair sits on one fader pair
and on the desk's stereo channels.
- The patch checks on the Inputs tab mark a pair whose L is on an even channel (to fix), and an L and R of one name that
  are not neighbours.
- **Put stereo pairs on odd channels** (in the patch checks) moves them: a pair moves back one when the channel before
  it is free, otherwise it and the channels after it move up one. Monitor mixes and monitor-desk levels move with their
  channels; a channel patched to its own socket keeps following its socket number, other patches stay where they are.
- Assistants using the Lapis tools cannot put a stereo pair on an even channel.

## Modular racks: cards (2.42)

A DiGiCo rack is built from cards of eight channels, and two racks of the same model can hold very different sets.
Under a modular rack on Desks & racks, **Cards** shows its slots and what is in them; the rack's inputs and outputs, its
sockets on the Inputs and Outputs tabs and the equipment list follow the cards.

- **SD-Rack** and **DiGiRack**: 7 input slots, then 7 output slots. Input and I/O cards (mic/line, 32-Bit Mic Pre, AES42,
  AES/EBU, ADAT, Dante, HD-SDI) go in input slots, output cards (DAC, 32-Bit DAC, AES/EBU out, Aviom) in output slots.
  An Aviom card takes two output slots. On an Optocore loop the input cards sit in one block from the first slot.
- **SD-MiNi** (4 slots) and **SD-Nano** (2 slots, optical only): any card in any slot, up to 32 and 16 in and out.
- **D-Rack**: 32 mic inputs and 8 line outputs built in, one option slot (8 line outputs, 4 stereo AES or Aviom); 28 mic
  inputs at 96 kHz. **D2-Rack**: 48 inputs and 16 outputs built in, two option slots.

Sockets are numbered per rack in slot order, eight per card: input cards first to last, then the output blocks (an I/O
card in input slot 7 sends its outputs on output block 7). A rack without its own card list counts as the Library
lists it (an SD-Rack: 7 mic cards and 7 DACs); **Library default** goes back to that. **Fill inputs with mic cards** and
**Fill outputs with line cards** fill the empty slots.

The Inputs tab warns when a microphone or DI is patched to a digital card's socket (AES/EBU, ADAT, Dante, HD-SDI) and
when 48V is on such a socket. Equipment lists the cards of every rack with its own card list, to pack with the rack.

## Patch, desk names and hot spares

Inputs › **Patch & names** shows each channel's sockets and its name on the desk.

- **Source A** is the socket the channel listens to. Empty means its own socket (in grey: rack inputs first, then
  local, then cards / network). Type another socket (`R2: In 05`, `Local In 03`, `Card In 12`) or the label your desk
  uses (`IO3 - 22`, `DME - 17`): a channel can come from anywhere. Channels on other labels get the filter *Other
  sources*. A socket that does not exist is marked red; one socket as source A of two channels is flagged.
- **B, C, D** are the alternative sources the desk can switch to: a hot-spare receiver, a second rack. Lapis puts
  them on the looms, the patch list and the cast plot (as the spare); the switching itself happens on the desk.
- **Desk name**: the name on the channel strip, as long as the console allows (8 characters on dLive, DiGiCo,
  Yamaha; 12 on X32 / M32; 16 on WING). Empty uses the suggestion in grey: "RX 1 - Diana" becomes "Diana",
  "Violin Close" becomes "Vln Cls". **Fill desk names** writes the suggestions in so you can edit them. The Console
  tab pushes these names.
- **Print patch** prints channel, desk name, instrument and sources. **Reset patch** puts every channel back on its
  own socket.
- Smart import reads columns called *Input A* … *Input D* (or *Source A*, *Socket*) and *Desk name*. A radio channel
  in the mic column ("RX 1 - Diana") with the receiver output as the instrument becomes the instrument, with the
  receiver output in the remarks.
- Smart import is on the **Rider** tab too (2.13): drop the channel list on the Rider card and press **Smart import
  <file name>**, or Smart import another list; Excel and Word files open in the reader at once.
- **What Lapis read** (2.13): above the table, what each column is and the questions Lapis cannot answer alone.
  Stage boxes in the socket column (RIO A, RIO B, DL32 B, Stagebox 2 …) are placed on racks (A → rack 1) with a
  proposed model you can change; their sockets become that rack's inputs. When no desk is chosen, or the desk cannot
  take those boxes, Lapis asks which desk it is (Import waits for the answer). Wireless channels in the list can go
  to the RF tab. Import writes the desk, racks and protocol to Desks & racks and tells you what it changed.
- Lists without a header row work too (2.11.1). Lapis tells the columns apart by what is in them: channel numbers,
  sockets ("RIO A - 01", "Stagebox 2-03", "R1: In 05", "Local 3": rack A or 1 becomes R1), mics, stands (tall, short,
  SRB, double extending … in English, Dutch, German, Italian, French) and the instrument. The stand becomes short or
  tall and the full stand text goes to the notes; what follows the mic model ("SM58 + Windshield", "DPA 4099 Bass")
  goes to the notes; "48v" anywhere in a row sets 48V and "W/O 48" turns it off. A mic that only says "DI" becomes a
  generic passive DI: choose the real box when you know it.
- Word (.docx) tables (2.12): the largest table in the document; merged cells keep their columns.
- PDFs are read by Lapis itself, without internet. The fuller PDF reader (pdf.js) is only fetched when Lapis's own
  reader cannot read a file. Numbers and Excel files cannot be opened in the browser: export them as CSV or PDF first.
- Instrument names in Dutch, German, French, Italian and Spanish (Fluit, Hobo, Fagot, Pauken, Kontrabass, Violino …)
  are recognised for the starting gain, the stage position and the channel-strip presets.

## Input patch on the desk (2.9)

Console › **Input patch** sets which desk input each channel listens to, from Source A in Inputs › Patch & names.

1. Open **How Lapis's racks show up on this desk** and check each stage box: which group of desk inputs it arrives
   on (AES50 A or B, Dante from input N, card, local) and from which input. Lapis fills in the usual cabling; change
   a row if yours differs. The card then shows, per channel, the desk input Lapis wants. On AES50 (X32, M32, WING)
   the usual cabling follows the port chosen next to each rack in System › Stage racks (2.19): a rack chained behind
   another on the same port starts after it, e.g. an S16 behind a DL32 on A arrives on A 33.
2. **Read desk patch** shows the desk's current patch next to it and ticks the channels that differ.
3. **Push patch** changes the ticked channels after a confirmation. The bridge only does it with **Allow patch
   changes** on in the Bridge panel. **Undo push** puts the desk back as it was.
4. The other way round: someone repatched on the desk? **Take desk patch into Inputs** writes the desk's patch into
   Source A (with **Undo**). Console › Desk report › Import into Lapis offers the same as "Input patch".

Per desk:
- **X32 / M32**: the desk patches in blocks of 8. Lapis uses the User In slots: a block with a changed channel is
  switched to User In, with the block's current sources copied first, so the other seven keep their source. 48V and
  gain then follow the new socket.
- **X Air / MR**: each channel's source (local or aux). **WING**: main and alternate source. **RIVAGE PM**: A and B.
- **CL / QL**: read and compare only; the desk does not take a patch change over its remote protocol. Patch in Dante
  Controller and on the desk, then read again to check.
- **DM7, DM3, TF, dLive, Avantis, SQ, DiGiCo**: the desk does not share its input patch remotely. The card says so;
  48V, gain and names still work.

## Buses, FX and amplifiers

Outputs › **Buses and FX** holds the desk's mix structure: groups, auxes, matrices, FX sends, mains and PFL, each mono
or stereo with a number and a name. **Paste a bus list** takes the columns from your spreadsheet in any order (type,
Mono / Stereo, number, name; the type may be on its first row only). Named auxes and matrices show their name in the
Digital source list ("Aux 3 · SR / SL FB"). **Add effect** lists internal FX, plug-ins (Waves, LiveProfessor) and
outboard with what feeds them and where they return. Lapis checks numbers used twice, more buses than the console
has, and FX fed from a bus that is not in the list. **Print** gives the bus and FX sheet.

Each output row has an **Amp**: empty uses the speaker's amp from the library (shown as default), or choose another
(d&b E8 on a D20 instead of a D6). On stereo rows the quantity is **per side** or **total**: 12 per side is 24 boxes,
24 total is 12 a side. The equipment list counts speakers and amplifiers from these.

## Other equipment

Equipment › **Other equipment** is for everything the library does not model: video (cameras, screens), comms,
cue lights, computers and licences, rigging, power. Type rows or **Paste a list** (with a header Group, Brand, Model,
Qty, Description, Remarks, or just the quantity and item columns). Items go into the equipment list under 6. Other
equipment, by group, and into the pick list and the quote.

## Channel presets (2.11, presets by instrument 2.40)

Inputs › **Channel presets** is the third view next to Input list and Patch & names: per channel a high-pass and a
low-pass filter, four EQ bands (frequency, gain, Q), a gate threshold and a compressor (threshold, ratio, attack,
release). Empty HPF, LPF, gate or compressor threshold means off; an empty EQ band is left as the desk has it.
- **Suggest for empty channels**: starting points for 37 instruments, matched by the input's name (kick, electronic
  kick, snare, toms, hi-hat, overheads, hand drums, percussion, bass, double bass, bass synth, electric and acoustic
  guitar, clavinet, piano, electric piano, organ, synth, pad, lead synth, lead and backing vocal, speech, sax, trumpet,
  trombone, tuba, brass, flute, piccolo, clarinet, bassoon, violin, viola, cello, strings, playback). The EQ comes from
  four EQ cheat sheets, the compressor's ratio, attack and release from Sound On Sound, ProSoundWeb, Dummies and the
  PreSonus BlueMax presets. Point at a value to see where it comes from (docs/SCIENCE.md, "Channel presets").
- **Thresholds and autogain**: the compressor threshold is set where the loudest peaks get 3 to 4 dB of gain reduction
  (2 on overheads and strings), from the channel's level after autogain (Console › Gain: Listen, then Stop). Before a
  measurement Lapis assumes the middle of the autogain window and a typical peak for the instrument; **Thresholds from
  autogain** sets them again from the measured average and peak (gates too: they open a fixed distance under the
  average). Push the suggested gains first: the levels assume them.
- **Release to tempo**: type the song's BPM (and a note value, or leave "nearest note") and every compressor's
  release follows the song: 60 000 ÷ BPM is a quarter note; Lapis takes the note value nearest each preset's own
  release (at 120 BPM: kick and vocal an eighth, 250 ms; acoustic guitar a quarter, 500 ms). Push to send it.
- **Preset** per channel: the built-in ones and your own (★); **Save as preset…** keeps a channel's settings under a
  name in the Library (2.43), for every show and every desk: see **Your presets in the Library** below.
- **Take from desk report**: the values of the last Console › Desk report (DiGiCo, Yamaha, WING, dLive).
- **Push to the desk**: DiGiCo, dLive / Avantis (HPF and EQ: their MIDI protocol has no gate, compressor or LPF),
  X32 / M32 and X Air (no LPF), WING, Yamaha over RCP (CL, QL, TF, DM7, DM3, RIVAGE) and over OSC (DM7, DM5, RIVAGE:
  filters and EQ; the protocol only sets, so no Undo; the DM3's list has no filters or EQ). Attack and release go to
  X32 / X Air and to the WING's own COMP model. Allen & Heath SQ and the Waves LV1 have no channel strip in their
  remote protocols. Tick the channels, push, confirm. The bridge only does it with **Allow channel strip changes** on
  in the Bridge panel; where the desk answers it reads the values first, so **Undo push** puts them back.

## Your presets in the Library (2.43)

Your channel strip presets live in the Library, not in one browser: they go with the library file (Export library),
the shows folder and every computer that has it. Values are desk-neutral (Hz, dB, Q, ratio, ms), so one preset goes
to any desk the push reaches. Presets saved in this browser before 2.43 move into the Library the first time.

Library › **Presets** lists them: name, what the preset holds, and per desk family what the push leaves out (a DiGiCo
takes four EQ bands, an X32 has no low-pass, Yamaha over OSC and dLive have no compressor, Yamaha RCP no attack and
release). Rename or add notes in place, **Duplicate**, **×** to delete (asks first; channels set with it keep their
values). **Export presets** writes a preset pack (.json) to share; **Import presets** adds a pack and asks before
replacing a preset of yours that has other values. **Reset to built-in** keeps your presets.

## Power (2.11)

Infrastructure › **Power**: everything that draws power, per location: consoles at their desk, racks on stage, amps and
powered boxes at their placement, IEM transmitters at monitors, network devices where they sit, plus **your loads**
(backline, lighting desk, video …).
- Per location: the draw, the current at the mains voltage, the **feed** that covers it with circuits loaded to 80 %
  (16 A single phase up to CEE 125 A three-phase, or several 32 A single-phase feeds where there is no three-phase),
  and on three-phase feeds the **phase balance** (L1 / L2 / L3, largest loads first; keep within about 20 %).
- **UPS**: tick the locations that must ride through a cut (desks, the network, the control computer); Lapis gives the
  UPS size (VA ≥ W / 0.7) and the battery for the runtime you set (W × minutes / 60 / 0.85).
- Figures are planning figures: the library's Power draw (W), or a typical value marked est. Run audio from its own
  distro, apart from lighting and video dimmers. **Print** gives the power plan.
- 2.12: **In the equipment list** (on by default) adds section 7, Power distribution: per location the distro (CEE
  in, 16 A outlets with RCD), the feed cable at the length you set (FOH 50 m, others 25 m), a power strip per five
  loads, a mains lead per load + 10 %, and the UPS. **On a generator** sizes one for sound: kVA = kW / 0.8 / the
  planned load (60–80 %), the next standard size up.

## Racks, cable call, amp patch and personal monitoring

- Equipment › **Racks**: one card per rack with its height in U and place. **Add item** puts the next device in the
  first free U; type the top U and the height, the model and the kind (device, patch panel, shelf, blank, power).
  The elevation draws itself; Lapis flags items that overlap or do not fit. A patch panel gets **Ports**: paste
  number, connector and what it carries per line. **Print elevations** prints every rack with its panels.
- Equipment › **Cable call**: looms and runs (name, cable, from, to, length, quantity, the lines inside) and loose
  cables. **Generate** starts from the loom plan (when it is on), the system link, the tie lines and the network
  cabling; a generated run you edit stays yours. **Paste loose cables** takes quantity, type and length rows (as in
  a cable call sheet). The equipment list gets 4.3 Cable call: every loom once and the loose cables by type and
  length. **Print** gives the cable call with the lines of every run.
- Outputs › **Amp patch**: every amplifier channel, worked out from the output rows (the amp on each row, boxes per
  channel from the library, each side of a stereo row on its own channels), with the bus and desk output that feed
  it. Give each amplifier a name, address, place and input type. **Print** for the system tech.
- Outputs › **Personal monitoring**: choose the system (A&H ME-1, Behringer P16, KLANG, Aviom), number the sources
  (**Sources from inputs** takes the used input channels) and list the mixers with musician, position and cable
  length. The equipment list gets 2.2 Personal monitoring: mixers, hubs and cables by length.

## Loom planner: several inputs at once (2.11)

In Inputs › Stage positions and looms, select inputs in the list: click one, **Shift-click** another for the range,
**⌘-click** (Ctrl on Windows) to add or remove one, or drag over several. Then **Assign position…** sets them all.

## Networks, VLANs and switch ports

Network › **Networks and VLANs** lists the show's networks (Dante primary and secondary, control, Waves, comms …)
with VLAN number, subnet and how addresses are given. Every cable in the Cabling list belongs to one of them, or is an
uplink (a trunk carrying all VLANs). **Switch port maps** shows every switch port by port: what is plugged in, its
network, VLAN and access or trunk; set a network on a free port to reserve it. Both print with the network sheet.

## Wireless accessories and receivers

RF › **Batteries, chargers and antennas**: **Work out from the RF list** counts the own channels per system and
suggests batteries (per transmitter, set how many), 8-bay chargers, antenna distribution and antennas, or IEM
combiners and antennas. Rename the rows to your models; they go into the equipment list as 3.1 Wireless accessories.

RF › **Receivers**: link each own channel to a receiver channel (receivers are added under Live › Wireless status),
then **Read receivers** to compare, or **Push to receivers** to set the frequency and the name (8 characters) on
Shure Axient Digital, ULX-D, SLX-D and QLX-D. The bridge only pushes when **Allow receiver changes** is on in the
Bridge panel; Lapis reads every channel back afterwards.

## Desk and device control (1.9)

- **Yamaha CL, QL, TF, DM7, DM3 and RIVAGE PM** (2.1: Yamaha's RCP over TCP 49280 for all of them). Console ›
  **Read desk** reads names and colours back, and Push sends the ones that differ (8 characters). Yamaha has no white:
  Lapis's White becomes Orange. The Gain card reads and sets preamp gain (−6 … +66 dB) on CL, QL, DM7, DM3 and RIVAGE,
  not on TF; autogain from the meters follows once the meter format is confirmed on a desk. Scenes: the Snapshots
  tab lists the current scene and recalls by number (with **Allow desk snapshots** on). On DM7 and RIVAGE, the
  Live tab's **Arm A / B** puts A and B buttons on every channel with a B source (Inputs › Patch & names): switch to
  the hot spare on the desk. 48V lives on the Rio / Tio stage box, not in the console's RCP list, so Lapis does not
  switch it on DM7, DM3, TF or RIVAGE. On CL / QL (2.9) Lapis switches 48V on the Rio / Tio itself: type each
  rack's address under Console › **Stage box addresses**. Before 2.1, DM7 / DM3 / RIVAGE used OSC (UDP 49900), which cannot read names back.
- **Allen & Heath dLive and Avantis (2.10)**: Lapis talks on the desk's MIDI channel, set under Utility › Control ›
  MIDI on the desk (A&H ship it on 12). Type the same number in Console › **MIDI channel** (it is the same setting as
  on the Snapshots tab). A desk on another channel stays silent. Preamp gain is read back; the desk report covers names,
  colours, gain, pad, 48V, HPF, the 4-band PEQ, main assign, faders and mutes of inputs, and the auxes, matrices and DCAs.
- **Allen & Heath SQ-5, SQ-6, SQ-7 (2.43)**: Lapis speaks the SQ MIDI Protocol (Issue 5) on TCP 51325, on the desk's
  MIDI channel (Utility › General › MIDI; the SQ ships on 1: Console › **MIDI channel**, the same setting as on the
  Snapshots tab). Set Console › **NRPN fader law** to the one on the desk (linear taper unless you changed it), or every
  level reads and sets wrong. What the protocol carries, Lapis does: **Identify desk**; the **desk report** (mute, LR
  assign, level and pan of every input, group and FX return; aux, FX send, matrix, LR and DCA masters; mute groups; and a
  **Sends** tab with every assigned aux, group, FX and matrix send); **Follow the desk** (the input last touched);
  **Buses and groups** (input → group routing, read back); scenes 1 … 300 from the Snapshots tab, with next / previous;
  and, for assistants, backups and Undo, every mute, level, pan / balance and assignment and the Soft Keys through the
  bridge's `/v2/sq` endpoint (changes only with **Allow desk parameter changes** and a confirmation). The SQ's MIDI has
  **no** channel or bus names, colours, preamp gain, pad, 48V, input patch, EQ, dynamics, meters or scene names: those
  stay on the desk or in A&H's SQ MixPad, so Console › Push preview shows the names to type in but has no Read / Push.
- **Allen & Heath dLive 48V**: Console › Read desk now reads 48V for every channel on a MixRack socket (sockets
  1 … 64, from the patch: a channel moved to another socket is read on that socket) and Push switches it, after
  the second confirmation, as on X32 and DiGiCo.
- **Live mismatch checks**: every line-check row shows what is off: a condenser without 48V, 48V on a dynamic or a
  passive ribbon, a desk name that is too long, and after Console › Read desk a desk name or 48V that differs from
  the list. **Checks** filters to those channels.
- **Follow the desk** (X32, M32, X Air, WING): the channel selected on the desk is marked on the line check and scrolled
  to, for a tablet on stage. DiGiCo, Yamaha and dLive / Avantis (2.10) have no "selected channel" in their remote
  protocols, nor does the SQ (2.43), so Lapis follows the channel you **last touch** on the desk instead (gain, fader, EQ, mute …); the Live tab
  says "last touched on the desk: ch N". Changes Lapis makes itself are not counted.
- **Sennheiser EW-DX** receivers (SSC, UDP 45): in Live › Wireless status choose *Sennheiser* for the receiver;
  battery, run time, RF and frequency show next to the Shure ones, and RF › Receivers pushes frequencies and names.

## X32 / M32: every parameter

Choose a Behringer X32 or Midas M32 on Desks & racks and fill in its address on the Console tab. Then:

- **Mixer**: channels, aux inputs, FX returns, mix buses, matrices, main LR / mono, DCAs, mute groups and automix. Pick
  a section, then the strip; **Find** searches the whole tab by name or address (`dca/3`, `threshold`).
- **Routing**: input and output blocks, user routing, every output, head amps (gain, 48V), Turbosound iQ, insert slots
  and DP48. **Effects**: the eight slots, with the loaded effect's own parameter names. **Desk setup**: links, mono /
  LCR, preferences, keys, solo and monitor, talkback, oscillator, user assign. **Recorder**: USB and X-Live!.
- Cards on **Snapshots** (scenes, cues, snippets: load, save, rename, copy, delete; preset libraries), **Metering**
  (any meter page or the RTA), **Network**, **Show control** and **Console** (identify, back up every parameter,
  restore a backup or an X32 scene file, save as a scene file, read or send a node).

Values are read when a section opens. A change waits (outlined) until **Send**; the Bridge panel's **Allow desk
parameter changes** must be on, Lapis asks to confirm and keeps the old values for **Undo last send**. Resets, formats,
network and clock changes ask a second time. **Follow the desk** shows changes made on the desk as they happen.
Lapis follows firmware 4: Identify warns when the desk runs older firmware.

## WING: every parameter

Choose a Behringer WING, WING Compact or WING Rack on Desks & racks and fill in its address on the Console tab. The
same tabs and cards then serve the WING, from *WING Remote Protocols* 3.1 (31 000+ values, 119 effect and plugin models):

- **Mixer**: channels 1-40, aux 1-8, buses 1-16, mains 1-4, matrices 1-8, DCAs 1-16, mute groups. A block that takes a
  model (filter, gate, dynamics, EQ) shows the parameters of the model loaded in it: change the model, **Send**, and
  Lapis reads the new model's parameters.
- **Routing**: every source (local, aux, AES50 A-C, StageConnect, USB, card, module, AES/EBU, user signals, oscillator)
  and every output, main / alt inputs. **Effects**: the 16 slots (premium models on 1-8) with the loaded model's own
  parameters. **Desk setup**: configuration, monitor buses, solo, talkback, RTA, meter bridge, clock, StageConnect.
  **Recorder**: W-Live SD cards (sessions listed with their dates) and the USB player and recorder.
- Cards on **Snapshots** (the open show's scenes: Go, Next, Previous), **Metering** (meters over the native interface,
  TCP 2222: channels, aux, buses, mains, matrices, DCAs, effects, sources, outputs …), **Network**, **Show control**
  (MIDI, OSC, DAW, GPIO, custom controls, layers, safes) and **Console** (identify, back up every parameter, restore a
  backup or a WING snapfile, save as a snapfile, read a node's children, values or description, send a node text line,
  learn the desk's own parameter list).

Sending, Undo, the Bridge switch and the second confirmation for network, clock and SD-card formats work as for the
X32. Lapis follows WING firmware 3.1: Identify warns when the desk runs older firmware.

## Yamaha: every OSC parameter

Choose a Yamaha DM7, DM7 Compact, DM5, DM5 Compact, DM3, DM3 Standard or RIVAGE PM on Desks & racks and fill in its
"For Mixer Control" address on the Console tab. The Mixer, Routing and Desk setup tabs then hold every parameter of
Yamaha's OSC specification for that desk (DM Series V2.0.0, DM3 Series V1.0.0, RIVAGE PM Series V1.0.2), sized to the
model: inputs, stereo inputs and FX returns (DM3), mixes, matrices, stereo, DCAs, mute groups, channel links, EQ,
filters, dynamics and delay (RIVAGE), sends, surround, cue and monitor, oscillator, patch.

Yamaha's OSC **only sets**: the desk cannot be read and does not report changes. The tabs show the values Lapis sent in
this bridge session; Undo goes back to the value Lapis sent before. Console card: what Lapis sent can be saved as a
file and sent again. Snapshots card: recall a scene by number (DM: list A or B, Next, Previous; all but RIVAGE: ask
the current scene). Recall needs "Allow desk snapshots", every change "Allow desk parameter changes".

## DiGiCo: every parameter

Choose a DiGiCo SD or Quantum desk on Desks & racks and set up External Control on the Console tab (the DiGiCo card
shows how). The Mixer, Routing, Effects and Desk setup tabs then hold every parameter of DiGiCo's iPad remote, the
Core2 V2 app: 893 addresses, read from the desk and sent to it.
- **Mixer**: inputs (preamp main and alt, 48V, pad, polarity, trim, mono / stereo, delay, high- and low-pass, the
  4-band EQ with dynamic EQ, compressor with multiband and de-esser, gate / ducker with key filter, inserts, pan,
  fader, mute, solo, control groups), auxes, groups and matrix outputs (the same, with 8 EQ bands), control groups,
  multis.
- **Routing**: aux sends (level, on, pan, pre / post), group routing, matrix sends, matrix inputs.
- **Effects**: the graphic EQs (32 bands, in, flatten).
- **Desk setup**: solo masters, talkback, Save the session on the desk.
- **Cards**: Snapshots (the list by name: a click recalls; next, previous, undo; new, update, rename, renumber, move,
  delete) and desk presets; Macros (fire, rename, delete, OSC macro buttons); Console (name, session, counts, layout
  banks); Meters.

The channel counts come from the desk. Times are in ms, levels in dB, frequencies in Hz, as on the desk. **Follow the
desk** shows changes made on the surface. Every change needs "Allow desk parameter changes"; snapshot, preset and macro
recall "Allow desk snapshots"; 48V "Allow 48V"; deleting a snapshot, preset or macro a second confirmation. **Back up**
reads the whole desk into a file (about a minute); **Restore** sends back only what differs. The desk's FX racks,
the input patch, I/O racks and Waves are not in External Control.

## Gain: starting gains and autogain

**Starting gains (Inputs tab, Gain column).** Type a gain, or leave it empty and Lapis suggests one in grey (hover to
see how): the gain that brings a typical source to about +7 dBu at the preamp: −15 dBFS, the middle of the −18 to −12 dBFS
window (0 dBFS = +22 dBu, as on most desks).
mic level (dBu) = sensitivity (dBV/Pa) + 2.2 + (source SPL − 94). The sensitivity comes from the library (maker's
spec, column *Sensitivity*) or, where the library has none yet, a typical value for the mic type (shown as typical).
The source level comes from the instrument name: kick ≈ 125 dB SPL, snare 120, toms 115, vocal 110 (100 on a
headset or lavalier), brass and guitar cab 110, overheads 110, hi-hat 105, piano 100, speech 100, acoustic and strings
95. DI boxes: line level (keys, playback) 12 dB, instrument 25–28 dB, acoustic pickup 30 dB. A **Starting gain**
in Library › Mics wins over the calculation: put your house values there (SM58 +27, say). The printed input list shows
typed gains, and suggestions in brackets.

**Live channel tiles (2.11).** On the Inputs tab, **Live meters** (next to the counts) turns the channel tiles into
input meters from the desk, in their rack colour, red above −6 dBFS, with a peak line: X32, M32, X Air and DiGiCo,
through the bridge. Read-only; it stops when you leave the tab.

**Autogain (Console tab, Gain card; X32, M32, X Air and DiGiCo).** On Yamaha CL, QL, DM7, DM3 and RIVAGE, WING (−3 …
+45.5 dB), dLive and Avantis (+5 … +60 dB) the card reads and sets gain and pushes the list gains, without Listen.

*DiGiCo (2.10):* Listen subscribes to the input meters through External Control, the way the SD App does. If the desk
gives fewer meter slots than channels, Lapis cycles through them in groups (each channel is heard part of the time).
DiGiCo does not document the meter scale, so check it once per desk: while listening, play a steady source (pink
noise, a held note) on one channel and press **Check the meter**. Lapis lowers that channel's gain 6 dB for about two
seconds, puts it back, and learns how the numbers map to dBFS (Allow gain changes must be on). The result is saved
with the show and shown on the card. The meter reads after the preamp and the digital trim.
1. **Read desk gain** reads the preamp gain of every used channel.
2. **Listen** captures the input meters (X32: the channel input meters before the fader; X Air: the 16 preamps);
   play the band, or do the line check one source at a time. **Stop and suggest** averages each channel's level over
   the moments with signal (RMS) and keeps the peak.
3. The target is a window: the average (RMS) should sit between −18 and −12 dBFS at the preamp, with the peaks under
   the ceiling (−3 dBFS). Channels already in the window are left alone ("in the window"); the others get the gain
   that puts them in the middle (−15 dBFS), less if the peaks would pass the ceiling ("(peak)"). Those channels are
   ticked; channels without signal get no suggestion. The window and the ceiling can be changed on the card.
4. **Push** sets the ticked gains after a confirmation (it warns when a channel goes up 10 dB or more). The bridge only
   does it when **Allow gain changes** is on in the Bridge panel. Lapis reads the desk back afterwards.
5. **Use list gains** suggests the starting gains of the input list instead (set the desk up before soundcheck), and
   **Keep in the list** writes the suggested gains into the input list.

## PA design

Infrastructure › **PA design** designs the loudspeaker system on the plan of the venue, for one or more phases of the
same event (an opening show, a match, a closing show) with one rig that does not move.

**2.29**
- **Auto-splay** aims the top box at the ears seen at the highest angle and the bottom box at the lowest (a balcony is no
  longer missed); the splays follow the range ratio (McCarthy 11.4.3). A single box is aimed after McCarthy 11.3.
- **Mirror** makes a linked copy: moving, turning or changing one changes the other. Untick *Linked* in the panel to
  free it.
- **Sections** have a resolution choice (Normal, Fine, Finest); Fine is the default.
- **Stage mics: bleed and noise floor** (card under Sections): per mic channel of the input list, its own level, the
  loudest other source at the mic, the PA spill at the show level and how clean the channel is, and its noise floor at
  the starting gain. An estimate from typical levels and stage positions.
- The equipment list carries a **flying frame** per flown hang (every array, a sub column off the floor, a point source
  marked flown), until *Send to Outputs* puts the rigging into Other equipment. Subs on the floor get no motor.

**The venue**
- **Import drawing**: the venue's **DWG** (AutoCAD R13 to 2018 and later) or **DXF** (text or binary), read on your own
  computer, also offline. The window shows the plan as it will come in, its size in metres and how many seats it has.
  - *Drawing units* come from the file, or are guessed from its size; an unlikely size for a venue is pointed out.
  - *Layers*: pick the ones to draw. Layers that are off or frozen in the drawing start unticked.
  - *Seat blocks*: every insert of a ticked block becomes a seat. When a drawing holds the same seats more than once (2D,
    3D, a seating plan), Lapis ticks one set: check the seat count against the venue's.
  - *Leave out details shorter than*: starts at 1 m, or more for a heavy drawing, to keep the show file small.
  - *Put the middle of the drawing at 0, 0*: for drawings made far from their origin (map coordinates).
  - **Build the venue**: Lapis measures the whole walkable venue from the drawing's 3D floors (solids, meshes, faces) and
    makes it one continuous surface, without gaps: stands, aisles, stairs, landings, walkways, the floor and the stage, each at
    its real height. A stand gets one plane through its rows (a seat drawn in 3D is measured from its own pan to the step where
    the feet are); a stepped stand's treads lie between that plane and one riser above it, as in d&b's own venues. Where two
    stands meet, they meet on the line where their planes cut each other. Borders are shared: a plane's edge is its neighbour's
    edge. Stair openings up to 14 m² are closed. Roofs, trusses and the way in from outside (ramps away from the seats) are left out.
    The window says how large the surface is, how much of it is within 10 cm of the drawing's floor, the widest crack between
    planes, and how far the seats are from it; red seats have no plane. The building runs in the background (about 10 s for an
    arena). *Standard* leaves out recesses under about half a square metre, *Precise* keeps every one (more planes), *Fewer
    planes* simplifies more. Parts get a type: stands with seats are audience, walkways and floor without seats corridor, the
    stage stage; all of them go to ArrayCalc as listening planes, so the level on stage and on the walkways is shown.
    No stage in the drawing: the window says so; add it with *Add stage*. A flat (2D) drawing has no heights: the blocks and
    the aisles between them become one surface, at the heights you set per area afterwards. Check one or two heights against
    the venue's own section: the planes are as right as the drawing.
  - 3D solids are read too: their upper faces are drawn and serve as floors.
  - Not drawn: curved 3D surfaces, add-on objects (walls from AutoCAD Architecture), texts, dimensions, hatches and the paper
    layouts. Files the drawing points to (xrefs) are named: ask for the drawing with its xrefs bound. A DWG from R12 or
    earlier needs saving in a newer version first.
  - An assistant (Claude or another MCP client, through the bridge's tools) can do the same import with
    `lapis_venue_from_drawing`: it shows the same numbers first and writes only when told to; the result is flagged for your
    review like everything an assistant writes.
- **Add audience area** (2.11): a main area in front of the stage (the origin is the stage front, the stage to the
  north, the audience to the south, the way new hangs aim). In the panel: width, depth, the bearing it faces, the
  centre of its front edge, **tilt from the ground** (a tribune, in degrees), front height, **standing or seated**
  (ear height 1.7 / 1.2 m; type your own to override) and the **floor** material. Select an area and click **+** on a
  side to add a connected one; behind a tribune it continues at the height the first one ends at.
- **Area types**: *audience*; *FOH* (the mix position, seated ear height); *corridor* (nobody there: nothing is aimed
  at it, its floor reflects); *stage* (**Add stage**: kept quiet in every phase, so the results show the system's
  level on stage, the bleed into open mics); *wall* (no listeners; indoors it counts in the room's absorption).
- **Draw outline**: click the corners of any shape; click the first point (or press Enter) to close it, Esc to stop.
  Outlines have a rake in metres per metre from their front edge instead of a tilt. Every area takes the imported seats
  inside it, or a 1 m grid when there are none.
- **Floors**: each area's material sets the floor reflection per octave, √(1 − α), where the floor is bare (and below
  500 Hz under people): grass and seats absorb the highs, concrete and asphalt reflect almost everything.

**Venue: indoors or outdoors (2.11)**
- **Indoors**: the room's length, width and height (**Fit around the areas** for a first guess, or 2.21 **Fit to the drawing**:
  the largest closed outline of the imported drawing; a room that is not a rectangle gets a box with the same floor area,
  and Lapis says its modes are an estimate) and a material for the
  floor outside the audience, the walls, the ceiling or roof and the stage end. Lapis shows the volume, surfaces and
  audience area, the **reverberation per octave** (Sabine and Eyring, occupied), the **Schroeder frequency** (below it
  single room modes rule the bass) and the critical distance. The room's modes are on the **Metering** tab (2.33).
  **Use for the predictions** sets the volume and T30 per octave that STI and the reverberant field use.
- **Outdoors**: no room box, no modes and no reverberant field; the ground is each area's floor material.
- Materials are typical published absorption coefficients; a measurement of the venue beats them.

**Hangs**
- **Add array**, **Add sub**, **Add fill**, then drag it on the plan; drag the dot on its arrow to aim it. The panel on
  the right has the name, the system it belongs to, the speaker, the number of elements, the trim (bottom of the
  flying frame), the horizontal dispersion, the position and the aim as a bearing (0° = up on the plan).
- **Auto-splay from the rake**: the highest ear per metre in front of the array (within ±55°) is its profile. The top
  element aims at the last row and the bottom element at the first. The splays follow the range ratio (last row ÷
  first row): the splay ratio between the top and bottom splays matches it, neighbours differ by no more than 1.5×,
  and no splay goes past the element's maximum (McCarthy). When the elements can't reach that ratio the panel says how
  many elements the array needs. Splays come in steps of 0.5° (Splay step under Room, air and assumptions). The level
  taper works per amp-channel pair, up to −6 dB. Untick it to type the top tilt and the splays yourself. The section
  under the panel draws every element where it hangs on the curve, with its aim landing on the rake, and the panel
  shows the range ratio, Q and the critical distance.
- **Delay (ms)** per hang, for fills and delays; see Alignment and fills.
- **Zones it covers**: by default every zone in front of the hang; tick zones to limit it.
- **Mirror copy** makes the left / right twin (W1 → E1, L → R).
- Speakers: any line array, sub or point source in the Library, or the brand-neutral classes **LA10C** (cardioid
  line-array element), **SUB18C** (flown cardioid sub) and **PS8** (compact fill), to design before the brand is
  chosen. **Speakers** holds the planning values per model (element height and weight, frame, horizontal, maximum
  splay, front width, rear rejection, cardioid spacing, maximum SPL, cardioid): take them from the maker's data
  sheet.

**Phases and presets**
- A phase is one use of the venue. Per phase each zone holds **Audience**, must **Keep quiet**, or is **Empty**, and
  each system (Stand system, Show system, subs …) plays at a level in dB or is **off**. Add phases and systems as
  needed. The rig is the same in every phase: only the zones and the levels change.
- **Layout** and **Coverage** switch the plan between the rig and the level at every seat, relative to the median
  audience seat of the phase; the chips pick the octave (63 Hz to 8 kHz, 2 kHz to start). Keep-quiet zones show as
  squares.

**Results**
- Per phase: the share of the audience within ±3 dB of the median seat (minimum variance) and the range that holds
  90%; the spill on keep-quiet zones at 2 kHz and in the lowest band the subs or mains reach; the share of seats where
  a second system within 10 dB arrives late enough to be heard as space (6–24 ms at 1 kHz) or as an echo (over
  24 ms); an STI estimate with and without crowd noise; and the level of the median seat with every element at full
  output. Warnings point at zones with weak coverage, too much spill, a low STI, arrays with too few elements, fills
  too far apart, unaligned fills, arrays that hang low and motors loaded over half their rating. The results are
  worked out in the background, so the tab stays quick while you edit.
- **Alignment and fills** (phase on screen): every pair of systems that meets within 3 dB, the time offset where they
  meet and what it sounds like without delay; the smaller system that arrives first gets a suggested delay, and
  **Apply the suggested delays** sets them. Fills list their spacing, where their coverage joins (unity line) and
  where it ends (limit line).
- **Room, air and assumptions**: temperature, humidity and altitude (speed of sound and air absorption), the sub
  crossover, whether the bare floor reflects, the volume, T30 per octave (empty bands follow the mid value), speech
  over crowd noise and the splay step.
- **Rigging**: weight per hang (elements, frame, 30 kg cable), motors per hang and the load per motor.
  **Balance**: for every line array, where its centre of gravity sits against the front and rear pick of the flying
  frame (horizontally, as ArrayCalc draws it). The array hangs on two motors only when it sits between the two; with
  too much downtilt it ends up behind the rear pick and the hang gets a note ("will not hang on two points"). The
  table then gives the front / rear pick loads, and "Per motor" is the heavier pick. **Fix** (or *Fix balance for all*)
  finds the smallest change that balances a hang with auto splays: up to 4 boxes fewer, a lower trim and / or the
  hang moved back from its seats, with the splays worked out again, both picks carrying 15 % or more, every first row
  still reached and the bottom kept above the seats' eyeline when it was. Hangs with manual splays get the advice
  instead. d&b KSL8 / KSL12 use the data-sheet depth and a 1 m pick span, calibrated on ArrayCalc 12; the
  brand-neutral LA10C is an estimate. Confirm the pick holes in the maker's software.

**A maker's models: d&b, ArrayCalc and R1**
- **Change speakers** swaps every hang of a model for another, keeping positions, aims and zones. It preselects the
  d&b SL-Series equivalents of the brand-neutral classes: LA10C → KSL8 (80°) or KSL12 (120°) by each hang's
  horizontal, SUB18C → KSL-SUB, PS8 → 8S. Maker models carry their data-sheet values (size, weight, pattern, maximum
  SPL, splay range) and their own horizontal; KSL splays come in 1° steps, so the splays are worked out again and
  typed-in splays are rounded. The panel warns below 6 cabinets per KSL array (d&b's minimum). Duplicate the show
  first to keep both versions.
- **ArrayCalc / R1** lists everything to enter in d&b ArrayCalc, in ArrayCalc's own terms: per source the position
  (x = depth from the stage into the audience, y = across, positive to house left), the height of the top front edge
  of the flying frame, the horizontal aim (positive towards +y), the frame angle and the splays, ArrayProcessing,
  delays and the amplifiers (one KSL per channel pair, as ArrayProcessing needs). Each zone becomes a listening plane
  (four corners with their height; keep-quiet zones as level-avoidance planes), and the systems and phases become R1
  groups and snapshots. Set the origin and the direction the audience faces to match your ArrayCalc venue; Mirror y
  flips the sides. **Download CSV** or **Print build sheet** to enter it by hand, or let Lapis write the project (below); R1
  then takes the system from the ArrayCalc project.
  2.15: the height is the frame's pick height ArrayCalc asks for (Lapis's trim is the top cabinet's front hinge; d&b KSL
  picks are 0.17 m above it), each array shows its front / rear pick load and the hole for a single pick point, and every
  amplifier gets a Remote ID for R1 (0.01, 0.02 … in source order, 60 per subnet; in the CSV too).
- **Export ArrayCalc project…** (in the ArrayCalc / R1 window, 2.25) writes the design as an ArrayCalc 12 project (.dbpr).
  Choose an ArrayCalc project of your own as the template (its venue and simulation settings stay; its sources, amplifiers
  and planes are replaced) and, when the design uses models the template does not hold, projects of yours that do: Lapis
  copies every cabinet, flying frame and amplifier from a project that already has that model, so ArrayCalc reads the file
  as its own. Projects you choose are kept in the shows folder as `ArrayCalc template.dbpr` and `ArrayCalc donors/`; once
  they are there the export is one click (no files to choose) and the project is saved in the shows folder's `ArrayCalc`
  folder, never over an existing file (*Download a copy* if you want it elsewhere). Needs the bridge. It writes:
  - line arrays and flown sub columns: the frame at the pick height, every box's angle and splay, the aim, the pick loads and
    single pick hole from Lapis's balance;
  - point sources (one ArrayCalc source per Lapis group and model) and ground SUB arrays (one position per hang);
  - amplifiers cloned from your project with their settings, Remote IDs one after the other, unused channels as ArrayCalc
    keeps them; delays as ArrayCalc shows them (0.3 ms amplifier, 5.9 ms ArrayProcessing, plus the alignment);
  - every audience zone as one listening plane with a height per corner.
  The window then lists what to finish in ArrayCalc: quiet zones (add level-avoidance planes), polarity, zones one plane
  holds poorly, models no project held. Open the file in ArrayCalc, check it, calculate ArrayProcessing and save it
  there: that makes it a native ArrayCalc file. Lapis never writes an ArrayCalc file from scratch.
- **Import ArrayCalc project…** (in the ArrayCalc / R1 window, 2.15) reads a d&b ArrayCalc project file (.dbpr,
  ArrayCalc 11 / 12) into the PA design. First Lapis says what is in it (sources, planes, amplifiers, ArrayProcessing,
  models it does not know); then **Replace the design** or **Add to the design**.
  - Listening planes become zones with their exact surface (the height of every corner; curved planes as ring
    segments), with ArrayCalc's listener height; other plane types come in as keep-quiet zones.
  - Line arrays and flown sub columns become hangs with ArrayCalc's frame angle and splays (auto-splay off) and the
    trim from the frame height; point-source groups one fill per cabinet; ground SUB arrays one stack per position.
  - Delays come in without ArrayCalc's 0.3 ms amplifier latency (and the 5.9 ms ArrayProcessing latency when any array
    uses it), so they read as Lapis alignment. Levels and mutes are listed for the phase presets.
  - Coordinates go through the origin and audience direction set in the window: a project made from the build sheet
    comes back where it was.
  - ArrayCalc's own rigging results stay with the show: the Rigging card gets an **ArrayCalc** column (weight without
    cable, front / rear pick, single pick hole, lowest edge) beside Lapis's numbers.
- **Level target over distance** (line arrays with the level taper, 2.15): *Even* (the same level everywhere, as
  before), *Falling* (0 / −3 / −3 dB per doubling of distance in the front, central and rear third: ArrayCalc's
  ArrayProcessing default) or your own slopes and borders. The taper only lowers channel pairs, by up to 6 dB;
  ArrayProcessing works per cabinet and per frequency, so use it in ArrayCalc for the real thing.
- **d&b KSL rigging from ArrayCalc** (2.15): KSL8 / KSL12 57.42 kg, KSL-SUB 83 kg, the KSL flying frame 51.2 kg, the
  cabinet pitch (0.3322 / 0.4525 m) and the centre of gravity are fitted to the pick loads ArrayCalc 12 gives for 7
  hangs (all within 10 kg); flown KSL-SUB columns get a balance too. The single pick hole is numbered 1 … 26 as in
  ArrayCalc (front pick 1, rear 26), and the load is shown in % of the DGUV 17 load limit, as ArrayCalc's Sources view
  does ("38 % of load limit" for 10 × KSL8). Lapis's weights add 30 kg of cable per hang.

**Measured responses (Tracebook)**
- Tracebook ([trace-book.org](https://trace-book.org)) is a non-profit community library of loudspeaker transfer
  functions measured in the field. Under **Speakers**, **Tracebook…** lists the approved measurements of that model,
  shows magnitude and phase, and **Use this measurement** puts it in the prediction: its magnitude shape and phase,
  smoothed to 1/6 octave and normalised over the passband (the level stays set by the rating). The measurement is
  fetched live from Tracebook when you ask (internet needed the first time), kept in this browser, and saved with
  the show; the Speakers card credits it and links to it. Nothing of Tracebook ships with Lapis.
- The Library shows the same measurements: the **~** button on a speaker row.
- **Subs and mains** (in Alignment and fills): per pair of sub system and main system playing in the phase, the
  delay and polarity that sum them best from half to twice the crossover frequency, at the seats where both arrive
  within 10 dB, with the real positions, and the measured responses where chosen. Lapis takes the smallest delay
  within 0.5 dB of the best, because delays one period apart line up the phase at the crossover too, and says how
  clear the answer is. **Apply** sets it on the subs (or on the mains when the subs would need less than none).
  Tracebook phase is relative to each analyzer's delay locator, and measurements come from different rigs: treat the
  answer as a starting point and measure the crossover on site.

**Out of the tab**
- **Send to Outputs**: one output row per hang (speaker, quantity, system, placement; trim, tilts and splays in
  Remarks), with a free bus and rack output when the console has one. Sending again updates those rows; your own
  rows stay. The amp patch, Equipment, the quote and the Diagram follow. Motors, flying frames and safety steels go
  into Other equipment, group Rigging. Brand-neutral speakers are added to your library with a "Generic 4-ch amp".
- **DXF overlay**: the hangs, aim arrows, coverage arcs and labels on layers 150-AUDIO_PA_*, in millimetres, to insert
  at 0,0 in the venue drawing.
- **Print**: the layout, the hangs, the presets, a coverage plan per phase, the results and the rigging.

**How the prediction works, and where it comes from**
- Summation: every element is summed as a complex pressure (level, distance, delay, polarity) at 9 frequencies per
  octave; the octave is their energy average. Arrays couple, overlapping fills comb (McCarthy, *Sound Systems: Design
  and Optimization*, 3rd ed., ch. 7; the method of Merlijn van Veen's calculators).
- Elements: a line source of the element's height vertically (Olson, *Elements of Acoustical Engineering*, eq. 2.24),
  hinged at the front edge on the curve of the splays; horizontally the stated coverage down to 25 000 ÷ (coverage ×
  width in mm) Hz and wider below, with the rear rejection of cardioid elements.
- Cardioid subs: a gradient pair, the rear source one spacing behind, delayed by spacing ÷ c and polarity inverted
  (McCarthy 10.2). LR4 crossover between subs and mains.
- Air: speed of sound from temperature, humidity and altitude (Cramer 1993), absorption per ISO 9613-1. A bare
  floor is an image source with reflection 0.9; seated audience absorbs above 500 Hz.
- Timing: under 6 cycles combs, 6–24 cycles is space, over 24 cycles an echo (McCarthy 5.3).
- Room and STI: Sabine absorption from volume and T30, the late field after Barron, STI per IEC 60268-16 (7 octaves,
  14 modulation frequencies, male weighting) from direct, early and late energy, without masking. Critical distance
  Dc = 0.057 √(Q·V/T).

- Walls and ceiling (2.12, Venue card › **Wall and ceiling reflections**): each element gets a first-order image in
  the side walls, the back wall, the stage-end wall and the ceiling of the room box, with the element's own pattern in
  the direction the real element sends that ray and √(1 − α) of the surface per octave (Allen & Berkley, 1979). The
  room box is centred on the areas (or on Room centre x / y); the stage end is the top of the plan. Off: free field
  plus the floor, as before. Compare the coverage map with and without.

**Level and hearing (2.12)**
- Set the **show level** (dB(A) LAeq) at the FOH area or the median seat and a **programme** (live music, dance,
  pink noise, speech). Lapis works out the A- and C-weighted level per seat from the system's response per octave:
  the median and loudest seat, the share of seats over your limit, LC − LA (bass weight).
- **Heard as (phon)**: the loudness per band at the median seat after ISO 226:2003; at lower levels the ear loses
  bass and top faster than mids.
- **Limits**: NL convenant 103 dB(A) LAeq,15 min at FOH, Gezondheidsraad advice 100 dB(A), GGD GHOR target 92 dB(A)
  at the loudest public place (88 for children), WHO 2022 100 dB LAeq,15 min, or your own. Check the rule that applies.
- **Coverage › dB(A)**: the programme A-weighted per seat, relative to the show level (0 = the show level).
  **dB(C)** (2.16): C-weighted, relative to the median seat; it shows where the bass builds up or thins out.
- **Crew exposure** (EU 2003/10/EC): the time at FOH and at the loudest seat to reach 80 and 85 dB(A) LEX,8h (3 dB
  exchange rate) and the LEX,8h of a show of the length you set.
- Crowd noise, the stage and the reverberant field are not added: measure on the day.

**Sections (2.14)**
- The venue cut by a vertical plane, like a prediction program's section view: the floor and the ear line of every
  area the cut crosses (green: audience, yellow dashes: kept quiet), the room's walls and ceiling (dashed), the hangs
  within 3 m of the cut with each element at its tilt, the rays of the top and bottom element (a fill: its vertical
  coverage), and the level in the whole plane in one octave (125 Hz … 4 kHz), relative to the median ear position on
  the cut, in the colours of the coverage map.
- **Long section**: through the chosen hang along its aim (**Through**); **Shift sideways** moves the cut off its axis,
  onto a seat block beside it. **Cross section**: square to that hang's aim, at a **distance from the hang** (half
  its throw to start with).
- Under the drawing (2.18): a level chart along the ear line on the same distance scale, with the ±3 dB band around the
  median shaded. 2.20: a second chart gives **dB(A)** along the ear line for the whole programme, with the show level,
  programme and limit of Level and hearing (the limit is the red dashed line). 2.21: a third chart gives the **STI**
  along the ear line (IEC 60268-16, on the bad … excellent bands), with the speech-to-noise ratio of the room settings
  (solid) and in a quiet room (dashed); the line under the drawing gives its average and worst tenth.
- Under the drawing: the spread along the ear line (80 % of the points) and the front and back tenth, so you see at a
  glance whether the far rows get as much as the near ones. Hangs further from the cut are named.
- Off the ear line there is no audience in the way: the plane shows the free field of the rig (plus the floor
  reflection below 500 Hz and the walls when ticked). The settings are kept with the show; **SVG** saves the drawing,
  and the PA print has a page with the long and the cross section of the current phase.
- 2.16: the cut shows on the plan as a dashed line from A to B. **Draw on the plan**, then click A and B on the plan
  (Esc stops): the **A–B** section runs exactly between them, anywhere in the venue. Long and Cross keep working as
  before; the drawn cut stays for A–B.

It is a design aid: no diffraction, no wind or temperature gradients and only first-order reflections from walls and
roof (when ticked). Check the final design in the maker's prediction software and measure on site.

## Metering (2.33)

Infrastructure › **Metering**: measure the system with Smaart, find the room's resonances and check the measurement
against the PA design.

1. **Smaart.** In Smaart, Options › Preferences › API: switch it on and note the port (26000 by default). In Lapis,
   type Smaart's computer (127.0.0.1 when it runs here) and the port, then **Connect**: Lapis shows Smaart's version and
   the open measurements, and can **Reset averages**, switch **Delay tracking** on or off and set the generator (**On…**
   asks first: it plays noise through the system). Read-only in the Bridge panel blocks all of these.
2. **Traces.** Smaart's API does not hand out trace data, so export each trace: right-click › **Export ASCII**,
   unsmoothed. **Add traces…** (or drop the files) reads Smaart, REW and Open Sound Meter text and CSV. A transfer
   function for the prediction check; unsmoothed (1/48 octave or finer) for the resonance analyser.
3. **Microphone positions.** **Add position**, then click the plan (it is the PA design's plan). Or type x and y in
   metres. The height is above the floor of the area under the microphone (empty: that area's ear height). Choose the
   trace measured there and type the delay Smaart's delay finder found.
4. **Prediction check** (the position chosen with the round button): the measurement against the PA design's
   predicted response there, in third-octave bands after one level offset, with the share within ±3 dB, a tilt above
   1 kHz and hints. Bands below the room's Schroeder frequency are shown but not scored. **Arrival time:** the
   predicted arrival against Smaart's delay; with two or more positions Lapis takes out the system's latency and shows
   what is left per position in milliseconds and metres.
5. **Resonance analyser:** narrow peaks above the trace's trend, with Q, ring time, the room mode they match, at how
   many positions they appear, and a cut to try for those common to several positions. Peaks between two
   cancellations are a comb filter (timing or a reflection), not a resonance: no EQ. Dips are listed, never boosted.

**Room modes** (from the room box on the PA design tab, Venue): the modes up to just above the Schroeder frequency, a
bar per third-octave (Bonello: the count should not fall as frequency rises) and the list from 20 Hz with order and
type (axial, tangential, oblique). Warnings: coincident axial modes, Bonello dips, wide gaps, a dimension that is a
whole multiple of another. The resonance analyser matches its peaks to these modes.

Everything about measuring and resonances is on this tab. The room box, its materials and the reverberation stay on
the PA design tab, because the predictions use them; so do the Tracebook speaker measurements, which are planning data
for the prediction, not measurements of your venue. The measurements, the
positions and the delays are saved with the show; the Smaart password is not.

## Day schedule

Metadata › **Day schedule** keeps the run of the show day, one row per item: time, end, what, who, where, type
(load-in / build, soundcheck, doors, show, changeover, break, load-out, end) and notes. The date of the day is in the
show details above it.
- **Paste a schedule**: copy the rows from the production sheet or a spreadsheet. Lapis recognises the usual headers in
  English and Dutch (Time / Tijd, End / Eind, What / Wat / Onderdeel, Who / Wie, Where / Waar / Locatie, Type, Notes).
  Without headers it takes the first time, a range like "09:30 - 10:30" as start and end, then what and who. The type
  is guessed from the words ("Generale/soundcheck" is a soundcheck, "Inloop" is doors, "Change-over" a changeover) and
  can be changed per row.
- Rows stay in time order; times after midnight (before 06:00) belong to the night, so a late show stays at the end.
- Checks: rows without a time, an end that is not after the start, two soundchecks or sets at the same time in the
  same place, and a soundcheck or show time in the show details that is not on the schedule.
- The first soundcheck and show fill the show details when those are empty; **Use for the show details** sets them
  from the schedule. Every printed list carries them, with the date next to the show time.
- **Print** prints the day schedule; the advance sheet has it as a box. Crew link: tick *Day schedule*.

## Tour schedule

Production › **Tour** keeps the days of a tour: date, kind of day (show, travel, day off, rehearsal, load-in, promo),
city, venue, load-in, soundcheck, doors, show and curfew, hotel, venue contact and notes.
- **Paste a schedule**: copy the rows from the tour book or the production's spreadsheet, with the header row. Lapis
  recognises the usual headers in English and Dutch (Date / Datum, Type, City / Stad, Venue / Zaal, Load-in / Opbouw,
  Show / Aanvang …) and dates like 2026-10-15, 15-10-2026, 15/10 or "do 15 okt". Without headers it takes the first
  date, the times in order (a single time is the show time) and city, venue and notes from the other cells. Without a
  year, the dates continue from the first one.
- Checks: show days without a venue or a show time, times out of order (soundcheck before load-in), two shows on one
  date, a short day from load-in to show, and seven or more working days without a day off.
- The card at the top shows today, or the next day. **Use for this show** copies that day's venue, soundcheck and
  show time into Metadata, so every printed list carries them.
- **Print** prints the schedule; **Calendar file** saves an .ics file for phones and laptops: one all-day entry per
  day with the times, hotel and contact, and an entry for each show time.

## Phases and suppliers (Equipment tab)

Many productions run in phases (rehearsals, then the tour) and hire part of the gear in.
- **Phases**: type them at the top of the Equipment tab ("Rehearsals, Tour"). Every line goes along in every phase;
  switch a phase off on a line to leave it out ("Tour only" appears in its remarks). Choose a phase to see only what
  goes along then: the printed list, pick list, quote and CSV follow your choice, and their title says the phase.
- **Supplier**: who delivers the line; empty is your own stock. Lines in Other equipment can carry a supplier too.
  Choose a supplier (or Own stock) to see only those lines. **Order per supplier** prints one page per supplier, for
  the hire order.
- **Alternative**: what may replace the line ("or DPA 4099"); printed in the remarks.
The choice of phase and supplier is not saved: opening Lapis again shows everything.

## Crew link

Metadata › **Crew link** gives the crew an always-current, read-only page with the lists you choose (input list, patch
list, output list, monitor mixes, tour schedule, advance sheet, equipment, cast, snapshots, show control) on their
phones and laptops. It needs the bridge running on this computer, and the crew on the same network.
1. **Switch on the crew link**. The bridge starts a second, read-only web server on port 52410 and shows the links,
   one per network of this computer (`http://192.168.1.20:52410/…`). Send the link to the crew (Copy).
2. Tick the lists to share. Lapis publishes after every save (or press **Publish now**); open pages reload by
   themselves within 15 seconds.
3. **New address** cuts off every link sent before. **Switch off** stops the server. The bridge keeps the setting and
   the last published page when it restarts.
Anyone on the network with the link can read the lists; nobody can change anything through it. The bridge's own
control port stays on this computer only. If port 52410 is taken, start the bridge with `--share-port 52411`.

## Festival changeover

On the festival system show (Desks & racks › Festival, with the acts and their stage times), the Live tab starts with
the **Changeover** card:
- a clock that counts down the set that is on, or the changeover to the next act, with the act after it;
- checks for overlapping acts and changeovers shorter than you plan (Plan … min; 15 by default); times after
  midnight belong to the same night;
- the running order with inputs and wireless per act, and **Prepare desk**: the act's channel names and colours go to
  the FOH desk in one step (channels the act does not use are cleared). Lapis reads the desk first, so Console ›
  **Undo** puts the previous names back. Faders, mutes, gain and 48V are not touched. It needs the FOH desk address on
  the Console tab and a desk Lapis can name (X32 / M32, X Air, WING, Yamaha, Allen & Heath, DiGiCo).

## Show control

Show › **Show control** documents how the show is run, for the show-control and sound crew:

- **Devices**: the QLab machines, LiveProfessor, Waves, the lighting desk, MIDI interfaces, timecode and switchers
  (Nemesis CCS-2, Radial SW8). Give a main and its backup the same *Pair* name; Lapis flags a pair without a backup.
  **From this show** adds the console, QLab and LiveProfessor machines.
- **MIDI targets**: who receives show-control MIDI, from whom, through what (MIF4 port 2), on which channel, with
  which message. The desk's scene recall comes from the Snapshots tab. **Typical theatre setup** adds Waves (ch 2),
  LiveProfessor (ch 3) and the lighting desk (note on, ch 10). Lapis flags two targets on the same channel on the
  same line. The routing matrix shows who sends to whom.
- **Timecode**: the start of every song (MTC or LTC), the frame rate and the source. **Paste a list** takes number,
  song and start (hh:mm:ss:ff, or hour, minute, second and frame in four columns). Lapis flags frames that do not
  exist at the frame rate and starts that go back in time.
- **GPIO**: GO buttons, cue lights, switcher contacts.
- **Print** gives the show-control sheet. Lapis sends nothing from this tab.

## Show log and wireless status

Live › **Show log**: **Start show** and Lapis writes down, with the time, every QLab cue that starts (however it was
fired), every scene change on the desk (with Follow the desk on), wireless warnings and the notes you type (Enter).
**End show** keeps the performance in the show file; **Report** prints the post-show report with running time,
counts and every entry.

Live › **Wireless status**: add your Shure receivers (Axient Digital, ULX-D, SLX-D, QLX-D: address, port 2202) and
tick **Watch**. Lapis reads battery bars, run time, charge, RF level, frequency, quality and interference every 3
seconds through the bridge, matches each receiver channel to the input with that name, shows the battery next to
the channel in the line check, and logs a low battery (1 bar or under 30 minutes) or interference once. Read-only:
Lapis never changes a receiver. The receiver must allow third-party control on the network.

Also on Wireless status (2.9): **Shure PSM 1000** transmitters (choose *Shure PSM*, port 2202): name, frequency, RF
power (10 / 50 / 100 mW), "on air" or "RF muted", input level; an RF mute goes into the show log. **Sennheiser
Digital 6000 and 9000** receivers (choose *Sennheiser*; Lapis tells the models apart): battery, run time,
frequency and the receiver's own warnings (RF low, AF peak …) as chips. **Sennheiser ew IEM G3 / G4 and 2000 series**
transmitters (2.10, choose *Sennheiser IEM*, port 53212; each transmitter has its own address): name, frequency and RF
mute. Wisycom and Lectrosonics publish no network protocol for third-party software.

## The terminal and the assistant

The **›_** button at the bottom right (or **Ctrl+`**) opens the terminal. It shows what is happening, all the time:
**Lapis** (what the app reports: desk reads and pushes, scans, questions you answered, errors), **Bridge** (every
message to and from desks and devices, and every request to the AI service) and **Assistant** (the conversation).
The buttons at the top filter the view.

Type in the prompt bar to ask a question or give an instruction, for example:
- *rename channel 5 to Snare bottom* · *put a Beta 91A on the kick* · *add two sidefills to the outputs*
- *what is wrong with my rack setup?* · *how many condenser mics do I have?*
- *read the rider*, or paste an input list and ask to fill the inputs.

The assistant reads and changes the show (inputs, outputs, desks and racks, RF, network, show details) and says what
it changed. It can also run the PA design (*how even is the coverage?*, *what delay for the front fills?*) and check or fill
the wireless plan (*plan the radio mics*). Every request that changed something gets an **Undo** button. Tick **ask first** to see each change and
press Apply or Skip. It never touches hardware: pushing to desks, 48V, snapshots, scans and LiveProfessor stay with
you. Esc stops it. Commands: **/help**, **/ai**, **/undo**, **/clear**, **/tab inputs**, **/status**, **/show bridge**.

### Shows made by an outside assistant

An AI client of your own (Claude, ChatGPT, a local model) can also build a show file from a rider with the Lapis tools.
The Lapis Bridge download carries them: in the client's settings for local tools (MCP), give the Lapis Bridge program as
the command with the arguments `--mcp` and `--root` followed by your shows folder. See `docs/AI-CLIENTS.md`. It writes a `.lapis.json` file; you open it with **Open show file**. It never touches the desk.

An assistant that cannot start local tools but can make web requests on this computer can use the running bridge
instead (`http://127.0.0.1:52400/v2/openapi.json`, with the pairing code).

**Live, in your browser** (2.27). Lapis tabs in the same browser share the open show: what one saves appears in the others within
a second, and a change you have not saved yet is kept. An assistant that works in your browser (Claude in Chrome) opens Lapis in its
own tab on the same address and changes the show there; your tab says "Changed by the assistant", and the values wait in the review
bar. While you type in a field, an update waits until you leave it.

**ChatGPT** (2.26) lives on the web and cannot reach your computer by itself. In the Bridge panel, switch on **ChatGPT and
other web assistants**: the bridge opens a tunnel (install `cloudflared` once: Mac `brew install cloudflared`) and shows
an MCP server URL to paste into ChatGPT (Settings › Apps & Connectors › Advanced › Developer mode, then Create, no
authentication) and an OpenAPI URL for a custom GPT. The address holds a long secret; anyone with it can use the
show-file tools while the switch is on, nothing else of the bridge, never the desk. **New secret address** retires the
old one; switch it off when you are done. `docs/AI-CLIENTS.md` has the steps. `docs/SCIENCE.md` says where each number
Lapis gives comes from and how far it is checked; assistants are told to answer from it.

**Working on the same show.** With Lapis Bridge running, open **Shows** and choose a folder under **Shows folder** (the folder
the assistant's Lapis tools use). **Put it in the folder** links the open show to a file there; **Open** opens one. A linked
show follows its file: what the assistant changes appears within a few seconds, what you change goes to the file. If both
changed, Lapis asks which to keep. Your gear library is kept in the same folder (`lapis-library.json`), so the assistant
picks from your own microphones, desks and speakers. **Unlink** stops it; the file stays.

Every value such an assistant set waits for you. A bar under the header says how many; **Review** lists them (input 5:
Snare top · SM57 · short stand). **Confirm** means you looked and it is right: one value, one part (inputs, outputs,
console and racks) or all. Change anything on its tab first. While values wait, Lapis asks before it sends names, 48V,
gain, patch or channel presets for channels
that an unreviewed value touches, and names those values.

### Choosing the assistant

Open **/ai** (or Metadata › AI assistant) and pick one. The assistant runs through Lapis Bridge, which keeps the key
in your user folder on this computer (`.lapis/ai.json`). The key is never stored in shows or in the browser.

| | What you need | Notes |
|---|---|---|
| **Claude** | an API key from console.anthropic.com | billed per use; reads PDF riders directly |
| **ChatGPT** | an API key from platform.openai.com | billed per use; reads PDF riders directly |
| **Gemini** | an API key from aistudio.google.com | free tier to try; use a paid key for clients' riders |
| **Local model** | Ollama on this computer or on the venue network | free, private, works offline; reads rider text |
| **Lapis engine** | nothing | built-in rules, offline; no terminal assistant |

A Claude Pro/Max, ChatGPT Plus or Gemini subscription cannot be used by other apps: Lapis needs an API key (or a
local model). **Save and test** checks the key and lists the models it can use; *Automatic* picks a balanced one.
What you send (the rider, show details, your questions) goes to the provider you chose.

For a local model: install Ollama, run `ollama pull qwen3` (or another model with tool support), and start it with
`OLLAMA_CONTEXT_LENGTH=16384` so the assistant's instructions fit.

## System processors (d&b DS100, Meyer GALAXY, ADM-OSC)

Desks & racks › System processors › **Add a d&b DS100**: fill in its control address (OSC on UDP 50010, enabled in
R1) and press **Identify** (name, firmware, matrix size of the licence, sample rate, loaded scene). **Parameters**
opens every parameter of d&b's OSC document 1.3.12 by section (matrix inputs, crosspoints, outputs, En-Scene
positioning and mapping areas, En-Space room and zones, sound object routing, Function groups, status) and channel:
edit, **Send**, **Undo**. **Read everything** reads all of it at once (and saves it as a file if you like). Scene:
Previous, Next, Recall 7 or 777.95, the loaded scene's name and comment (scenes are made in R1). Meter sections take
a meter reading; Status and Settings send any address of the document, patterns included. Device clear asks twice.
Changes need "Allow desk parameter changes", scenes "Allow desk snapshots".

**Add a Meyer GALAXY** (408, 816, 816-AES, Bluehorn 816): its address, port 25004 (the second GALAXY on a computer
25104 …, a virtual GALAXY 50504 …) and model. **Parameters** holds every control point of Meyer's GALAXY Programming
Guide: input, output and matrix processing (EQ, U-Shaping, filters, atmospheric, delay, gain, mute, polarity),
device inputs and outputs, link groups, SIM3, system, project and snapshots, entity, and the status points (AVB,
clocks, hardware, network, meters). **Ranges from the device** asks it for each shown point's range, default and
units. **Follow the device** shows changes made in Compass as they happen. Project and snapshots: list, recall (with
the settings to keep, e.g. mutes), update, create, delete. System and Entity: any address with regular expressions,
any ASCII line, ping. Network settings, run mode, front-panel lockout and mute relays ask twice.

**Add an ADM-OSC renderer** for object-based (immersive) sound: L-ISA, SPAT Revolution, d&b En-Bridge, HOLOPHONIX,
TiMax panLab and others that speak ADM-OSC 1.0. Fill in its address, the port it listens on (4001), the return port
it answers on (4002) and the number of objects, then **Identify**: Lapis asks object 1 for each kind of message and
shows what the renderer answers (not every renderer takes every message; one that never answers can still receive).
**Parameters**: per object its position (azimuth, elevation, distance or x y z, also as one packed message), width,
gain (linear: 1 = 0 dB, 0.5 ≈ −6 dB), reference and maximum distance, mute and name; the listener (position, yaw
pitch roll); a scene change text. Edit, **Send**, **Undo**, **Read everything**. **Names from the input list** gives
object n the name of input channel n, ready to send. **Listen 5 s** makes Lapis the receiver: point a desk, QLab or a
tracking system at this computer and see each object's position in both forms, gain in dB, mute and name, who sent
and how many messages. Listen cannot share its port with a renderer running on the same computer: use another port.
Positions: azimuth positive to the left, x positive to the right, y to the front, z up. Changes need "Allow desk
parameter changes".

## LiveProfessor

1. In LiveProfessor: Options › Project Options › Osc Control › **Enable OSC Control**, Input Port **50055**,
   Output Port **50056** (or the numbers shown in Lapis). Set the controller (feedback) address to **127.0.0.1** when
   LiveProfessor runs on this computer, or to this computer's IP address when it runs on another one.
2. **Save the project and open it again**: LiveProfessor reads its OSC ports when the project loads.
3. In Lapis: Network › Scan network lists LiveProfessor when it runs on this computer (**Add LiveProfessor**), or
   Desks & racks › LiveProfessor › Add instance. **Find it here** shows the ports LiveProfessor really listens on.
4. **Connect**: Lapis lists the snapshots and the tempo. Without feedback the buttons still send; the message tells
   you what to set in LiveProfessor to get feedback.

### Build a session from the input list (2.30)

Desks & racks › LiveProfessor › **Build session…** makes a LiveProfessor project with one chain per input channel,
each on its own insert (in and out on the same channel), so every source gets the processing you use for it.

1. **Template**: one of your own LiveProfessor projects (.rack2). Save one from LiveProfessor with your interface
   selected (e.g. the DAD Core 256), your buffer and OSC ports, and one empty chain. Its chains are replaced.
2. **Chains from**: an earlier show's project (.rack2), or chain files made with `lapis-cli lp-chains`. Lapis picks
   a chain per channel by source (kick, snare top, overheads, bass, lead vocal, panel mic, playback …) and by the
   words in the name, so "Snare bottom" gets your snare-bottom chain and "Tom 2" your tom 2 chain. Plugin settings
   are copied as they are in that chain.
3. Overheads, backing tracks and other L/R pairs become one stereo chain when your chain for them is stereo.
   Spare channels and sources Lapis does not recognise pass straight through (the table says why).
4. **Input 1 is insert channel**: for inserts that start later (MADI 33 …). Groups and the master: give each the
   insert channel it uses, or leave it empty to leave it out.
5. **Download the project**, open it in LiveProfessor and check the routing before the show. Side-chain inputs
   (a kick-keyed EQ on the bass, say) stay open: connect them in LiveProfessor.

The dialog names the plugins your chains need that are not in Library › **Plugins**. There, **Scan this computer**
reads the VST3, AU, VST and CLAP folders through the bridge (names only, nothing is loaded) and adds what is new;
your notes stay. Untick *Runs natively* for plugins that need DSP hardware (UAD-2, SoundGrid).

From the terminal: `lapis-cli lp-chains "Last show.rack2" --out chains` keeps the chains of a project as a chain
library; `lapis-cli lp show.lapis.json --template LP-base.rack2 --chains chains --out "Show (Lapis).rack2"` builds one.

## Desk reports and import (2.7–2.10)

Console › **Desk report** reads everything the desk tells, read-only and in the background: DiGiCo, Yamaha (RCP),
WING and dLive / Avantis. Names, gain, 48V, patch, filters, EQ, dynamics, mutes, faders, mix / bus, matrix and DCA names; parameters
your model does not answer are listed under *Not available*. **Import into Lapis** asks what to take over (names,
sources, 48V, gain, input patch, buses, snapshots, DCAs, session name) and shows how many values change first.
Avid S6L has no report: VENUE 8.2 speaks OSC only through Events programmed on the desk and answers no questions.

## Capacity checks (2.10)

Show › Desks & racks also checks: **AES50 per port** (48 channels each way at 48 kHz; racks go on ports A, B … in
order, then daisy-chain from the first ones, so a third S32 on an X32 shares port A with the first; 2.18: choose the
port next to each rack in System › Stage racks when you cable it differently); **option cards**
(card inputs and outputs within the desk's slots: X32 / M32 one 32 × 32 card, WING 64 × 64, CL three 16-channel MY
cards, QL two, Quantum 338 and S31 two 64-channel DMI cards); **Yamaha CL / QL stereo channels** (8 stereo input
channels on top of the mono ones: inputs past the mono count need to be L/R pairs). The library (version 6) has the
DiGiCo counts and d&b amp ratios from the makers' data sheets; anything you edited yourself is kept.

## Where Lapis's desk protocols come from

Lapis talks to each desk in the desk maker's own remote protocol: from the maker's published specification where there
is one, from open-source projects (MIT) and community documentation, or from watching a desk we have access to. Every
detail and its source is listed in PROTOCOL-SOURCES (in the Lapis source package). No other company's app is
decompiled or copied. Drivers marked *beta* are tested against Lapis's pretend desks; *verified* means checked on a
real desk, with the firmware.

## Addresses and long tabs (2.11)

- The desk's and stage boxes' addresses are one value: typed in the Console tab they show in the Network tab, and
  changed in the Network tab (or by Auto IP addresses) the Console tab uses them.
- Long tabs show a side index of their cards by the scroll bar (Outputs also per use: Main PA, Monitors, IEM …); click to
  jump, › to fold it. The page keeps room for it, so it covers nothing.
- 2.12 Outputs at high channel counts: from 12 rows the rows come in groups per use with a header (rows, boxes,
  models, rows still without a rack output); ▾ folds a group away (remembered per show), **Fold all / Unfold all**.
  **Columns** hides Type, Amp, Qty, Placement, ID or Remarks. Inputs (2.13): from 48 channels the Mic and Clip lists fill in when
  opened and in the background, so 144 channels draw quickly. From 24 rows the long drop-downs fill in when you open
  them (and in the background), so a 96-row list draws in a few hundredths of a second instead of a third.
- 2.14 Inputs at 48 channels and more: a header before each run of one instrument family (drums and percussion, bass,
  guitars, keys, vocals, strings and brass, playback and talkback, spare), with how many channels in it are in use;
  ▾ folds it away (remembered per show), **Fold all / Unfold all**, and the side index lists the runs. Up to three
  spare channels stay in the run before them. **Columns** (Input list view) hides Stand, Clip / mount, 48V, Gain,
  Multi, Rack input, ID or Remarks. A rack filter (R1, R2 …) shows the channels without the headers.
  2.16: **Groups** chooses by instrument, by rack (R1, R2 …, Local) or off; 2.19 also **by stage position** (the
  row's Stage position, or the one Lapis guesses from the source). The printed input list and patch list have the same group headers, and the CSV a Group column (2.20).
- **Patch from a sentence** (Patch & names, 2.17): type where each group goes, for example *drums and bass on rack 1,
  vocals to rack 2, spares for the vocals on rack 2, wireless local, the rest on rack 2*. Lapis understands instrument
  families, wireless, channel numbers (*ch 5*, *ch 1-12*), source names (*kick*, *lead vocal*), stage positions (*stage left*, *downstage*, *the riser*, *position keys*, or with
  a family: *guitars stage left*, 2.19), multis by their name in the Multi column (*the DSL multi*, *multi 2*, 2.20)
  and *the rest*; *spare*
  or *backup* fills Source B, *third source* / *source C* and *fourth* / *source D* fill C and D (2.18). Channels in use take the next free socket on their box, in channel order. **Preview**
  lists every move and what it could not read; nothing changes before **Apply**.

## Keeping your work safe

Your shows live in this browser: since 2.17 in its database (IndexedDB, no 5 MB limit), with a quick copy of the
open show in its local storage. Use **Save show file** before clearing the browser, changing computer, or
sending a show to someone. Shows shows how much of the browser's storage is in use (about 5 MB) and the size of each show (2.16). When it is full, the banner says so with the size and
the number of shows: save the show as a file, then delete shows you have saved. The library can be exported and imported on the Library tab.

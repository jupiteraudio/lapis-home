#!/usr/bin/env python3
"""Build the Lapis wiki (lapis.jupiteraudio.org/wiki/) from the user guide.

Source of truth: docs/USER-GUIDE.md and docs/SCIENCE.md in the Lapis repository,
copied into tools/wiki/src/. After a release:

    cp ../Lapis/docs/USER-GUIDE.md ../Lapis/docs/SCIENCE.md tools/wiki/src/
    python3 tools/wiki/build.py --version 2.37.0

Pages are put together from the guide's sections (see PAGES below); the short
intro of each tab is written here. Needs: pip install markdown
"""
import argparse, html, json, os, re, sys
import markdown

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(ROOT, 'wiki')

# ---------------------------------------------------------------- guide parsing

def load(name):
    with open(os.path.join(HERE, 'src', name), encoding='utf-8') as f:
        return f.read()

def clean_versions(md):
    """Drop release markers such as (2.11), 2.12:, **2.29** that only matter in a changelog."""
    V = r'[1-3]\.\d{1,2}(?:\.\d)?'
    md = re.sub(r'\s*\((?:since )?' + V + r'(?:\s*[–-]\s*' + V + r')?\)', '', md)
    md = re.sub(r'(?m)^\*\*' + V + r'\*\*\s*\n', '', md)
    md = re.sub(r'(?<=\.) ' + V + r': ([a-z])', lambda m: ' ' + m.group(1).upper(), md)
    md = re.sub(r'(?<=[.;,]) ' + V + r': ', ' ', md)
    md = re.sub(r'(?m)^(\s*(?:[-*]\s+)?)' + V + r': ([a-z])', lambda m: m.group(1) + m.group(2).upper(), md)
    md = re.sub(r'(?m)^(\s*(?:[-*]\s+)?)' + V + r':\s+', r'\1', md)
    md = re.sub(r'\((?:since )?' + V + r', (?=[A-Za-z])', '(', md)
    md = re.sub(r', ' + V + r'\)', ')', md)
    md = re.sub(r' or ' + V + r' (?=\*\*)', ' or ', md)
    md = re.sub(r'\(' + V + r': ', '(', md)
    return md

def sections(md):
    """## Heading -> body (### subsections stay inside their ## section)."""
    out, cur, buf = {}, None, []
    for line in md.splitlines():
        m = re.match(r'^## (.+)$', line)
        if m:
            if cur: out[cur] = '\n'.join(buf).strip()
            cur, buf = m.group(1).strip(), []
        elif cur:
            buf.append(line)
    if cur: out[cur] = '\n'.join(buf).strip()
    return out

def norm(h):
    return re.sub(r'\s*\([^)]*\)\s*$', '', h).strip()

GUIDE = {norm(k): v for k, v in sections(load('USER-GUIDE.md')).items()}
USED = set()

def sec(name, start=None, end=None):
    """A guide section, optionally cut from the line containing `start` up to the line containing `end`."""
    key = norm(name)
    if key not in GUIDE:
        sys.exit(f'guide section not found: {name!r}. Sections: {sorted(GUIDE)}')
    USED.add(key)
    lines = GUIDE[key].splitlines()
    if start:
        i = next((n for n, l in enumerate(lines) if start in l), None)
        if i is None: sys.exit(f'start marker {start!r} not in {name!r}')
        lines = lines[i:]
    if end:
        i = next((n for n, l in enumerate(lines) if end in l), None)
        if i is None: sys.exit(f'end marker {end!r} not in {name!r}')
        lines = lines[:i]
    return '\n'.join(lines).strip()

# ---------------------------------------------------------------- pages

GROUPS = ['Start', 'Production', 'Infrastructure', 'Documentation', 'Desk', 'Show', 'Data', 'Reference']

def P(slug, title, group, summary, parts):
    return dict(slug=slug, title=title, group=group, summary=summary, parts=parts)

PAGES = [
  P('getting-started', 'Getting started', 'Start', 'Open Lapis, your licence key, your first show, keeping your work safe.', [
    ('md', """Lapis runs in your browser: [open Lapis](../../app/). There is no account. It works best in Chrome and Edge
(Firefox too; Safari works for planning, Chrome is best for the desk link). Everything you make is saved in that
browser on this computer.

## Your licence key

The documentation is free for everyone, also for paid work, with no key: rider, metadata, tour, inputs, outputs,
equipment, diagram and the library, with every export. Design, measurement, RF, desk control and show tools unlock
with a key: a free Non-commercial key (students, teachers, charities, hobby use) or a commercial licence. See
[pricing](../../#pricing) and the [licence summary](../../#licence).

Your key arrives by email from Polar, our payment provider. Paste it in the app under **Metadata › Licence**, or in
the **Bridge panel › Licence** if you use the [Bridge](../bridge/).

## Your first show

1. **Start from the rider.** On the [Rider](../rider/) tab, paste or open the rider or an input list, or start from a
   template. Lapis, or your [assistant](../assistant/), builds the input list from it.
2. **Check what it got.** Go through the [Inputs](../inputs/): mics, DIs, stands, 48V. Anything you enter once flows
   into every list and drawing that needs it.
3. **Patch.** Set the console and stage racks on [Desks & racks](../desks-racks/), then patch the inputs
   (Inputs › Patch & names). Lapis checks them against the real limits of your gear.
4. **Print and share.** Input list, stage plot, [system diagram](../diagram/), [equipment list](../equipment/),
   advance sheet: print to PDF, or save the show file to share.
5. **Talk to the desk** (with the Bridge and a key): [Console](../console/) reads the desk and pushes names, colours
   and 48V. Never during a show.
"""),
    ('h2', 'Keeping your work safe'), ('sec', 'Keeping your work safe'),
    ('md', """Use **Save all shows** (next to **Report a problem**) now and then for one backup file with every show in
this browser."""),
  ]),
  P('bridge', 'The Lapis Bridge', 'Start', 'The program that lets Lapis talk to desks, wireless, QLab, Smaart and the network.', [
    ('md', """The Bridge is a small program on your laptop. It lets Lapis talk to your desks, wireless, QLab, Smaart,
LiveProfessor and the network, and it opens Lapis for you, already paired. You only need it for hardware and for
working with files in a shows folder: everything else works in the browser alone.

## Install and start

[Download the Bridge](../../download/) for Mac (Apple Silicon or Intel), Windows or Linux and start it. Lapis opens
in your browser at `http://127.0.0.1:52400/`; bookmark that address. The programs are not signed yet, so the first
start needs one extra step (the download page shows it per system). Allow **Local Network** (macOS) or private
networks (Windows firewall) when asked.

Reading from devices is free. Sending changes to them needs a licence key: paste it in the **Bridge panel › Licence**.
The licence check sends only your key, about once a month.
"""),
    ('h2', 'The Bridge panel'), ('sec', 'The Bridge panel'),
    ('h2', 'Start options'), ('sec', 'Starting Lapis', {'start': '- Options:'}),
  ]),

  P('rider', 'Rider', 'Production', 'Paste or open a rider; Lapis reads the input list, mics and consoles named.', [
    ('md', """**Rider**: paste or open a rider; Lapis reads the input list, the mics and the consoles named, and scores the
show against it. Smart import also reads plain channel lists, from Excel (as CSV), Word and PDF."""),
    ('h2', 'Smart import'), ('sec', 'Patch, desk names and hot spares', {'start': '- Smart import reads columns'}),
    ('h2', 'Review (shows made by an assistant)'),
    ('md', """Where the assistant said where a value comes from, that line is under the value; stand-ins and values it was
not sure of come first. Every value an assistant set waits for you: see [The terminal and the assistant](../assistant/)."""),
  ]),
  P('metadata', 'Metadata', 'Production', 'Show details, your details, files and backup, advance sheet, revisions, share file and the crew link.', [
    ('md', """**Metadata** (the show tab): show details, your details, files and backup, advance sheet, revisions, share file,
the licence key, the AI assistant and the **crew link**. **Report a problem** saves a short text file with the
version, your browser and the last errors (your show only if you tick it) to attach to the
[feedback form](../../feedback/)."""),
    ('h2', 'Crew link'), ('sec', 'Crew link'),
    ('h2', 'AI assistant'),
    ('md', 'Metadata › **AI assistant** picks the assistant: see [Choosing the assistant](../assistant/#choosing-the-assistant).'),
  ]),
  P('tour', 'Tour', 'Production', 'The days of the tour with venues, times, hotels and contacts.', [
    ('md', """**Tour**: the days of the tour (shows, travel, days off, rehearsals) with venues, times, hotels and contacts."""),
    ('h2', 'Tour schedule'), ('sec', 'Tour schedule'),
  ]),

  P('desks-racks', 'Desks & racks', 'Infrastructure', 'FOH and monitor consoles, stage racks, SoundGrid, LiveProfessor, festival mode and capacity checks.', [
    ('md', """**Desks & racks**: FOH console, stage racks (any number), monitor desk, Waves SoundGrid, LiveProfessor, and what
the console can run (every rack rated, with the maximum per console). Festival mode. **Card / network inputs** and
**outputs** add channels from option cards or the network (Dante, MADI, Waves), after the rack and local channels.
On the festival system show, the [Live](../live/#festival-changeover) tab runs the changeover."""),
    ('h2', 'Capacity checks'), ('sec', 'Capacity checks'),
    ('h2', 'LiveProfessor'), ('sec', 'LiveProfessor'),
  ]),
  P('pa-design', 'PA design', 'Infrastructure', 'The loudspeaker system on the venue plan: arrays, subs, fills, coverage, STI, levels, rigging, ArrayCalc.', [
    ('md', """**PA design**: the loudspeaker system on the venue plan: arrays, flown subs and fills, auto-splay from the rake,
coverage per phase (one fixed rig, a preset per phase), spill on areas that must stay quiet, an STI estimate and the
rigging loads. **Send to Outputs** puts the hangs on the [Outputs](../outputs/) tab.

The level limits cover the Netherlands, Germany (DIN 15905-5), Switzerland (V-NISSG), France (décret 2017-1244, with
its dB(C) limit), Flanders (VLAREM), the EU and WHO. Check the rule in force where the show is. Every method and its
source: [Methods and sources](../methods/)."""),
    ('sec', 'PA design'),
  ]),
  P('metering', 'Metering', 'Infrastructure', 'Smaart link, measured traces, mic positions, prediction check, resonance analyser and room modes.', [
    ('sec', 'Metering'),
  ]),
  P('network', 'Network', 'Infrastructure', 'Every device between desks and racks: IP plan, cabling, VLANs, switch ports, scan and monitoring.', [
    ('md', """**Network**: every device between desks and racks (interfaces, bridges, switches, routers, computers), routes, IP
plan, cabling and topology. **Scan network** finds and identifies devices; **Find connections** works out the cabling;
monitoring shows switch ports and UPS state live. Scan also finds QLab computers and LiveProfessor."""),
    ('h2', 'Networks, VLANs and switch ports'), ('sec', 'Networks, VLANs and switch ports'),
    ('h2', 'Addresses'), ('sec', 'Addresses and long tabs', {'end': '- Long tabs show'}),
  ]),
  P('power', 'Power', 'Infrastructure', 'Power per location: draw, feeds, phase balance, UPS, distro and generator.', [
    ('sec', 'Power'),
  ]),
  P('rf', 'RF', 'Infrastructure', 'Wireless channels, intermodulation, location check, accessories and receivers.', [
    ('md', """**RF**: wireless channels, intermodulation and spacing checks, time on air, and the location check for the
Netherlands (with German and Belgian border transmitters).

Outside the Netherlands: under **Coordination rules** set Region to **Own ranges** and type the ranges you may use
("470-694, 823-832", from the national regulator's table or your licence). The checks, **Suggest** and the print
follow them. Lapis has a table for the Netherlands only; rules differ per country (free use, registration, a
temporary authorisation), so check with the regulator.

**Suggest** places microphones from the bottom of their range and in-ear transmitters from the top, keeps at least
4 MHz between the two groups and stays 100 kHz inside the edges of the licence-free ranges, where the ranges allow.
Wireless lists export for Shure Wireless Workbench and Sennheiser WSM."""),
    ('h2', 'Wireless accessories and receivers'), ('sec', 'Wireless accessories and receivers'),
  ]),

  P('inputs', 'Inputs', 'Documentation', 'Input list, stage plot, patch and desk names, channel presets, starting gains and looms.', [
    ('md', """**Inputs**: the input list with presets, monitor mixes, stage positions and looms. **Stage plot**: a plan of the
stage drawn from the stage positions, one block per position with its channels, wedges and in-ear mixes at the
position named in their use; drag a position to where it stands (or select it and use the arrow keys), **Print stage
plot** for the page."""),
    ('h2', 'Patch, desk names and hot spares'), ('sec', 'Patch, desk names and hot spares', {'end': '- Smart import reads columns'}),
    ('md', 'Reading riders and lists into the input list: see [Rider › Smart import](../rider/#smart-import).'),
    ('h2', 'Patch from a sentence'), ('sec', 'Addresses and long tabs', {'start': '- **Patch from a sentence**'}),
    ('h2', 'Channel presets'), ('sec', 'Channel presets'),
    ('h2', 'Starting gains and live meters'), ('sec', 'Gain: starting gains and autogain', {'end': '**Autogain'}),
    ('md', 'Autogain from the desk meters is on the [Console](../console/#autogain) tab.'),
    ('h2', 'Loom planner'), ('sec', 'Loom planner: several inputs at once'),
    ('h2', 'Long lists'), ('sec', 'Addresses and long tabs', {'start': '- Long tabs show', 'end': '- **Patch from a sentence**'}),
  ]),
  P('outputs', 'Outputs', 'Documentation', 'Output list, buses and FX, amplifiers, amp patch and personal monitoring.', [
    ('md', """**Outputs**: the output list with the amp per row, presets, monitor mixes and looms, and **Buses and FX**. The
[PA design](../pa-design/) sends its hangs here."""),
    ('h2', 'Buses, FX and amplifiers'), ('sec', 'Buses, FX and amplifiers'),
    ('h2', 'Amp patch and personal monitoring'),
    ('sec', 'Racks, cable call, amp patch and personal monitoring', {'start': '- Outputs › **Amp patch**'}),
  ]),
  P('equipment', 'Equipment', 'Documentation', 'Everything to bring: by phase and supplier, other equipment, racks, cable call, power, quote and pick list.', [
    ('md', """**Equipment**: everything to bring (by **phase** and **supplier**), other equipment (video, comms …), racks and
patch panels, the cable call, tie lines, power per location, quote and pick list. Outputs also has the **amp patch**
and **personal monitoring**; Network has **networks / VLANs** and **switch port maps**; RF has **batteries, chargers
and antennas** and **receivers**."""),
    ('h2', 'Phases and suppliers'), ('sec', 'Phases and suppliers'),
    ('h2', 'Other equipment'), ('sec', 'Other equipment'),
    ('h2', 'Racks and cable call'),
    ('sec', 'Racks, cable call, amp patch and personal monitoring', {'end': '- Outputs › **Amp patch**'}),
    ('md', 'Power distribution in the equipment list: see [Power](../power/).'),
  ]),
  P('diagram', 'Diagram', 'Documentation', 'The USITT system diagram, built from the lists and the network, editable.', [
    ('md', """**Diagram**: a USITT / TSDCA system diagram built from the lists and the network, laid out automatically and
editable. It follows the USITT Sound Documentation Recommended Practice. Every device on the
[Network](../network/) tab, every rack and console on [Desks & racks](../desks-racks/) and every playback computer
(QLab, LiveProfessor) appears in it; add an audio route on the Network tab (QLab → Dante → FOH) to draw it. Print it
with the other documents, or export it."""),
  ]),

  P('console', 'Console', 'Desk', 'Read the desk, push names, colours and 48V, input patch, gain and autogain, desk reports.', [
    ('md', """**Console**: read the desk, compare with your lists, push names, colours and 48V (X32 / M32, X Air, DiGiCo, dLive,
CL / QL through the Rio / Tio), undo. On a DiGiCo also the desk's snapshots: list, recall, next and previous.
Desk drivers are in beta: see [what is confirmed on real hardware](../../hardware/), and try them on the desk
before a show."""),
    ('h2', 'Connecting a desk'), ('sec', 'Connecting a desk'),
    ('h2', 'Desks and devices'), ('sec', 'Desk and device control'),
    ('h2', 'DiGiCo SD and Quantum'), ('sec', 'DiGiCo SD and Quantum'),
    ('h2', 'Input patch on the desk'), ('sec', 'Input patch on the desk'),
    ('h2', 'Autogain'), ('sec', 'Gain: starting gains and autogain', {'start': '**Autogain'}),
    ('h2', 'Desk reports and import'), ('sec', 'Desk reports and import'),
    ('h2', "Where Lapis's desk protocols come from"), ('sec', "Where Lapis's desk protocols come from"),
  ]),
  P('live', 'Live', 'Show', 'QLab show control, the show log, wireless status, the line check and the festival changeover.', [
    ('md', """**Live**: QLab show control (with main and backup), the show log, wireless status and the line check; on a festival
system show also the **changeover** clock."""),
    ('h2', 'QLab'), ('sec', 'QLab'),
    ('h2', 'Show log and wireless status'), ('sec', 'Show log and wireless status'),
    ('h2', 'Festival changeover'), ('sec', 'Festival changeover'),
  ]),
  P('snapshots', 'Snapshots', 'Show', "The show's scenes with DCA assignments, MIDI recall, triggers, cast plot and checks.", [
    ('sec', 'Snapshots'),
  ]),
  P('show-control', 'Show control', 'Show', 'Show-control devices, MIDI targets, timecode and GPIO.', [
    ('sec', 'Show control'),
  ]),
  P('library', 'Library', 'Data', 'All gear Lapis knows; add your own, with day rates and power figures.', [
    ('md', """**Library**: all gear Lapis knows (consoles, stage racks, mics, DIs, speakers, amplifiers, network devices,
wireless, plugins); add your own, with day rates and power figures. Every model carries where its data comes from
and when it was checked.

- **Mics**: a **Starting gain** here wins over Lapis's calculation; put your house values in (SM58 +27, say). See
  [Inputs › Starting gains](../inputs/#starting-gains-and-live-meters).
- **Speakers**: the **~** button on a row shows the measured responses from Tracebook. See
  [PA design › Measured responses](../pa-design/).
- **Plugins**: **Scan this computer** reads the VST3, AU, VST and CLAP folders through the Bridge (names only,
  nothing is loaded) and adds what is new; your notes stay. Untick *Runs natively* for plugins that need DSP hardware
  (UAD-2, SoundGrid). Used by [LiveProfessor › Build session](../desks-racks/#liveprofessor).
- **Export** and **Import** the library to move it between computers. With a shows folder, the library is kept there
  as `lapis-library.json`, so an assistant picks from your own gear."""),
  ]),

  P('assistant', 'The terminal and the assistant', 'Reference', 'The built-in terminal, AI assistants inside and outside Lapis, and reviewing what they set.', [
    ('sec', 'The terminal and the assistant'),
  ]),
  P('methods', 'Methods and sources', 'Reference', 'What Lapis calculates, by which method, from which source, and where the method stops.', [
    ('science',),
  ]),
]

# ---------------------------------------------------------------- rendering

LINKS = [
    (r'`?docs/AI-CLIENTS\.md`?', '[the AI clients notes](../assistant/)'),
    (r'`?docs/SCIENCE\.md`?', '[Methods and sources](../methods/)'),
    (r'System › Stage racks', 'Desks & racks › Stage racks'),
    (r'Show › Desks & racks', 'Infrastructure › Desks & racks'),
]

def fix_links(md):
    for a, b in LINKS:
        md = re.sub(a, b, md)
    return md

def slugify(s):
    s = re.sub(r'<[^>]+>', '', s).lower()
    s = re.sub(r'[^a-z0-9 -]', '', s)
    return re.sub(r'\s+', '-', s.strip())

def render_md(md):
    md = fix_links(clean_versions(md))
    md = re.sub(r'(?m)^\*\*([^*\n]{2,60})\*\*\s*$', r'### \1', md)   # bold-only lines are sub-headings
    out = markdown.markdown(md, extensions=['tables', 'sane_lists', 'toc'],
                            extension_configs={'toc': {'slugify': lambda v, sep: slugify(v)}})
    return out

def page_body(p):
    chunks = []
    for part in p['parts']:
        kind = part[0]
        if kind == 'md':
            chunks.append(part[1])
        elif kind == 'h2':
            chunks.append('## ' + part[1])
        elif kind == 'sec':
            name = part[1]
            kw = dict(part[2]) if len(part) > 2 and isinstance(part[2], dict) else {}
            chunks.append(sec(name, **kw))
        elif kind == 'science':
            sci = load('SCIENCE.md')
            sci = re.sub(r'^# .*\n', '', sci, count=1)
            chunks.append(sci)
    md = '\n\n'.join(chunks)
    # demote: page title is h1, guide ### stay h3
    return render_md(md)

CSS = """:root{color-scheme:dark;--bg:#0f1216;--panel:#171b21;--panel2:#1d222a;--ink:#eef1f5;--mute:#9aa4b2;--line:#2a313b;--acc:#4c8df0;--red:#b8322a;--gold:#d4a73c}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}
a{color:var(--acc)}
header{position:sticky;top:0;z-index:5;background:rgba(15,18,22,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
header .in{max-width:1240px;margin:0 auto;padding:0 22px;display:flex;align-items:center;gap:16px;height:60px}
header img{height:30px;display:block}header .tag{color:var(--gold);font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:12px}
header nav{margin-left:auto;display:flex;gap:20px;font-size:14px}header nav a{color:var(--mute);text-decoration:none}header nav a:hover{color:var(--ink)}
.layout{max-width:1240px;margin:0 auto;padding:0 22px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:40px}
aside{position:sticky;top:60px;align-self:start;max-height:calc(100vh - 60px);overflow:auto;padding:22px 0 40px;font-size:14.5px}
aside input{width:100%;padding:9px 12px;border-radius:9px;border:1px solid var(--line);background:var(--panel);color:var(--ink);font:inherit;margin-bottom:14px}
aside .g{color:var(--gold);font-weight:600;letter-spacing:.08em;text-transform:uppercase;font-size:11.5px;margin:16px 0 4px}
aside a{display:block;color:var(--mute);text-decoration:none;padding:3px 8px;border-radius:6px}
aside a:hover{color:var(--ink)}aside a.on{color:var(--ink);background:var(--panel2)}
main{padding:34px 0 70px;min-width:0}
.crumb{color:var(--mute);font-size:13px;letter-spacing:.06em;text-transform:uppercase}
h1{font-size:2.3rem;line-height:1.1;margin:.2em 0 .3em;letter-spacing:-.01em}
.lead{color:var(--mute);font-size:1.1rem;margin:0 0 26px;max-width:46em}
main h2{font-size:1.45rem;margin:2.1em 0 .5em;padding-top:.4em;border-top:1px solid var(--line)}
main h3{font-size:1.1rem;margin:1.6em 0 .4em}
main p,main li{max-width:48em}main li{margin:.3em 0}
table{border-collapse:collapse;margin:1em 0;font-size:.94em;display:block;overflow-x:auto}
th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{color:var(--mute);font-weight:600}
code{font:.86em ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--panel2);padding:1px 5px;border-radius:5px;word-break:break-word}
.toc{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:12px 18px;margin:0 0 10px;font-size:14.5px}
.toc b{color:var(--mute);font-weight:600;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.toc a{display:inline-block;margin:3px 16px 3px 0;text-decoration:none}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin:10px 0 6px}
.card{display:block;background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px;text-decoration:none;color:var(--ink)}
.card:hover{border-color:var(--mute)}.card b{display:block;margin-bottom:4px}.card span{color:var(--mute);font-size:14px;line-height:1.5}
.pn{display:flex;justify-content:space-between;gap:12px;margin-top:50px;padding-top:18px;border-top:1px solid var(--line);font-size:14.5px}
footer{border-top:1px solid var(--line);color:var(--mute);font-size:13.5px}footer .in{max-width:1240px;margin:0 auto;padding:22px}
.hit{display:none}
@media (max-width:860px){.layout{grid-template-columns:1fr}aside{position:static;max-height:none;padding-bottom:0}header nav{display:none}}
"""

SEARCH_JS = """<script>
(()=>{const q=document.getElementById('wq');if(!q)return;let idx=null;
const links=[...document.querySelectorAll('aside a[data-s]')];
q.addEventListener('input',async()=>{const v=q.value.trim().toLowerCase();
 if(!idx){try{idx=await (await fetch(q.dataset.idx)).json()}catch(e){idx=[]}}
 links.forEach(a=>{const p=idx.find(x=>x.slug===a.dataset.s);const t=((p&&p.text)||a.textContent).toLowerCase();
  a.style.display=!v||t.includes(v)?'':'none'});
 document.querySelectorAll('aside .g').forEach(g=>{let n=g.nextElementSibling,any=false;while(n&&n.tagName==='A'){if(n.style.display!=='none')any=true;n=n.nextElementSibling}g.style.display=any?'':'none'});
});})();
</script>"""

def shell(title, desc, body, active, depth, version):
    up = '../' * depth
    nav = []
    for g in GROUPS:
        items = [p for p in PAGES if p['group'] == g]
        if not items: continue
        nav.append(f'<div class="g">{html.escape(g)}</div>')
        for p in items:
            cls = ' class="on"' if p['slug'] == active else ''
            nav.append(f'<a{cls} data-s="{p["slug"]}" href="{up}wiki/{p["slug"]}/">{html.escape(p["title"])}</a>')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Lapis wiki</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="{up}assets/favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
</head>
<body>
<header><div class="in"><a href="{up}"><img src="{up}assets/lapis-logo.svg" alt="Lapis"></a><a class="tag" href="{up}wiki/" style="text-decoration:none">Wiki</a>
<nav><a href="{up}app/">Open Lapis</a><a href="{up}download/">Bridge</a><a href="{up}#pricing">Pricing</a><a href="{up}feedback/">Feedback</a></nav></div></header>
<div class="layout">
<aside><input id="wq" type="search" placeholder="Search the wiki" aria-label="Search the wiki" data-idx="{up}wiki/search.json">
<a{' class="on"' if active == 'index' else ''} href="{up}wiki/">Overview</a>
{''.join(nav)}
</aside>
<main>
{body}
</main>
</div>
<footer><div class="in">Lapis {html.escape(version)} · made by <a href="https://jupiteraudio.org">Jupiter Audio</a>, Den Haag · <a href="{up}">Lapis home</a> · <a href="{up}privacy/">Privacy</a> · Something missing or wrong? <a href="{up}feedback/">Tell us</a></div></footer>
{SEARCH_JS}
</body>
</html>
"""

def strip_tags(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--version', required=True)
    a = ap.parse_args()
    os.makedirs(OUT, exist_ok=True)
    index_data = []
    order = [p for g in GROUPS for p in PAGES if p['group'] == g]
    for i, p in enumerate(order):
        body = page_body(p)
        h2s = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body)
        if len(h2s) < 2:
            h2s = re.findall(r'<h3 id="([^"]+)">(.*?)</h3>', body)
        toc = ''
        if len(h2s) >= 2:
            toc = '<div class="toc"><b>On this page</b><br>' + ''.join(
                f'<a href="#{sid}">{t}</a>' for sid, t in h2s) + '</div>'
        prev_ = order[i - 1] if i > 0 else None
        next_ = order[i + 1] if i + 1 < len(order) else None
        pn = '<div class="pn"><span>' + (f'← <a href="../{prev_["slug"]}/">{html.escape(prev_["title"])}</a>' if prev_ else '') + \
             '</span><span>' + (f'<a href="../{next_["slug"]}/">{html.escape(next_["title"])}</a> →' if next_ else '') + '</span></div>'
        full = (f'<div class="crumb">{html.escape(p["group"])}</div><h1>{html.escape(p["title"])}</h1>'
                f'<p class="lead">{html.escape(p["summary"])}</p>{toc}{body}{pn}')
        d = os.path.join(OUT, p['slug'])
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, 'index.html'), 'w', encoding='utf-8') as f:
            f.write(shell(p['title'], p['summary'], full, p['slug'], 2, a.version))
        index_data.append(dict(slug=p['slug'], title=p['title'], text=strip_tags(full)[:20000]))

    # overview
    cards = []
    for g in GROUPS:
        items = [p for p in PAGES if p['group'] == g]
        if not items: continue
        cards.append(f'<h2 id="{slugify(g)}">{html.escape(g)}</h2><div class="cards">' + ''.join(
            f'<a class="card" href="{p["slug"]}/"><b>{html.escape(p["title"])}</b><span>{html.escape(p["summary"])}</span></a>'
            for p in items) + '</div>')
    intro = ('<div class="crumb">Lapis wiki</div><h1>The Lapis wiki</h1><p class="lead">Lapis plans and documents a live-sound system '
             'and talks to the desk: from the rider to input and output lists, desks and stage racks, the network, RF, equipment '
             'and a USITT system diagram, to names, colours and 48V on the desk. One page per tab, in the order of the app.</p>'
             '<p>New here? Start with <a href="getting-started/">Getting started</a>. Want to know where a number comes from? '
             'See <a href="methods/">Methods and sources</a>.</p>')
    with open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(shell('Overview', 'The Lapis wiki: every tab and function of Lapis, the live-sound system design and documentation app.',
                      intro + ''.join(cards), 'index', 1, a.version))
    with open(os.path.join(OUT, 'search.json'), 'w', encoding='utf-8') as f:
        json.dump(index_data, f, ensure_ascii=False)

    unused = sorted(set(GUIDE) - USED - {'What you get', 'Starting Lapis', 'The tabs'})
    print(f'{len(order)} pages written to {OUT}')
    if unused:
        print('guide sections not on any page:', unused)

if __name__ == '__main__':
    main()

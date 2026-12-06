# PhotoBooth Pro

PhotoBooth Pro is the Windows software Live Audience Photography LLC (LA Photos) uses to photograph a live television audience and sell the picture before the guest leaves the building. It is built for the booth at Price Is Right tapings: a photographer on a Canon DSLR, a sales desk with a dye-sub printer, and iPads on the floor. Bryan Michaels wrote it. The GitHub account for this showcase is [BryanMichaels](https://github.com/BryanMichaels).

The production source is private. It handles guest photos and order records. This repository is a public description of the software. It does not contain the application, guest data, or credentials.

## Real booth output

These are real photos from Price Is Right tapings. Guests signed waivers, so the pictures are shown as-is, without blurring. Metadata was stripped. There are no guest emails, order records, or live QR codes in these files.

**Finished composites** from the booth: a solo guest, a couple, a group of five, and a larger group, all on the Showcase Showdown / Big Wheel backdrop.

<p>
<img src="photos/example-01.jpg" alt="Finished composite: one guest on the Big Wheel backdrop" width="48%">
<img src="photos/example-02.jpg" alt="Finished composite: a couple on the Big Wheel backdrop" width="48%">
</p>
<p>
<img src="photos/example-03.jpg" alt="Finished composite: a group of five on the Big Wheel backdrop" width="48%">
<img src="photos/example-04.jpg" alt="Finished composite: a large group on the Big Wheel backdrop" width="48%">
</p>

**Before the composite.** The camera original of the first photo, shot on the white seamless at the booth:

<p>
<img src="photos/example-05.jpg" alt="Camera original of the solo shot, before backdrop replacement" width="48%">
</p>

## The problem

A taping does not wait on a photo lab. The sequence that has to finish while the guest is still standing there is:

1. The photographer takes the picture on a tethered DSLR.
2. The studio backdrop is replaced with the backdrop the guest is buying.
3. A 6×8 inch print is made on a dye-sub printer.
4. The guest gets a digital copy, by scanning a QR code or by email.

Two computers share one show. The capture computer does not print. The sales computer does not shoot. Phones and a flaky venue network sit between them. A lost file or a print that was marked done and never came out is a guest who paid for a photo they do not have.

Off-the-shelf booth software did not cover that split, the printer, and the sale on the floor. PhotoBooth Pro is the program written for it.

## What the app does

One executable, two roles, chosen on a welcome screen.

**Capture station.** Watches the camera, assigns the shot a show tag and a sequence number, fits it to print size, removes the background, composites the selected backdrop, and writes the print file. The same station uploads the files the sales desk needs.

**Sales station.** Watches the shared show folder, shows the photos, prints, and delivers. It also serves a touch page to the iPads. The iPads browse, star a guest's set, and ask the sales computer to print or deliver. They do not hold the photo library.

**Demo mode** runs the capture path when no camera is attached, which is how the UI is exercised without hardware.

Payment stays in Square. The app counts units of fulfillment — prints that finished, and digitals that were handed over by QR or email — per show and per day. It does not record the sale.

## Key features

- **Print size is fixed.** Every print file is 2400×1800 pixels, 6×8 inches landscape at 300 dpi, sent to a DNP DS40. A file of any other size is rejected before it is spooled.
- **The shot survives a bad cutout.** Background removal runs on the GPU (rembg, `u2net_human_seg`, DirectML on the production AMD machine). If removal fails, times out, or returns a mask that does not look like a person, the app still writes a plain print of the original and flags that frame so it can be retried.
- **Sellable files go first.** One upload worker. The finished photo and its small sidecar are priority 0. Cutouts and the print-fit original used for retouching are priority 1. The full camera original is priority 2 and can be held until the booth is quiet. A failed job steps aside so the next file can go.
- **Two paths to the sales desk.** Files upload to the shared show folder. The capture station can also hand the sellable file straight to the sales station on the local network. Whichever copy arrives first is kept. A sales-side edit is not overwritten by an older copy.
- **Two capture computers can share a show.** Before numbering a new shot, a station can read the highest sequence already in the shared folder and raise its own counter. The counter never moves backward.
- **Printing is verified.** Jobs wait while the printer is blocked. A sheet counts as printed only after the spooler has drained and the job is not blocked. The queue is saved to disk. After a restart, restored jobs are offered to the operator. They are not printed automatically.
- **The floor UI is a web page** served by the sales station: a grid labeled with the show and the photo number, swipe between frames, print, QR, and email. The page shows at most one day at a time.
- **Guest lock on the sales computer** turns the desk into a browse-only gallery with a proof watermark on screen. Delivery and editing stay off until the operator unlocks. The iPads are how staff keep selling during that lock.
- **State is JSON files**, written to a temp name in the same folder and renamed into place. A locked file is retried and left intact. A file that is not valid JSON is moved aside. There is no database.
- **Vendor libraries that can crash stay out of the booth process.** Printer status and the Canon camera library each run in a short-lived child process. The parent treats a dead child as "no data" and keeps shooting.

## Architecture

```mermaid
flowchart LR
  subgraph cap [Capture station]
    Cam[Canon DSLR]
    Flow[Capture workflow]
    Gpu[Background removal]
    Files[Print file and layers]
    Cam --> Flow --> Gpu --> Files
  end
  Files --> Up[Upload queue]
  Up --> Share[Shared show folder]
  Files --> Lan[Local handoff]
  subgraph sales [Sales station]
    Watch[Folder watcher]
    Gal[Gallery and present view]
    Prn[DNP DS40]
    Pad[iPad page]
    Share --> Watch
    Lan --> Watch
    Watch --> Gal
    Gal --> Prn
    Gal --> Del[QR or email]
    Pad --> Gal
  end
```

Only the UI thread touches widgets. Camera, GPU, print, and network work post results onto a queue that the window drains on a timer. If a timer throws, it reschedules itself, and a watchdog restarts a stalled pump so a bad callback cannot stop the next shutter.

On disk, a show day is split on purpose. Sellable finals live under the event, the date, and the show. Camera originals live in a separate source tree. Cutouts and sidecars live in a work tree, and each backdrop is stored once. The project notes record why. One measured event folder held 19,740 files and 72.1 GB, and 5.3 GB of that (7 percent) was the sellable photos. The rest was duplicated layers and originals. `layout.py` rounds that same folder to 72 GB. Older finals are left where they are, because a guest QR code is a link to an exact path.

## Tech stack

Production dependencies are pinned in the private repo's `requirements.txt` for Windows 11 and Python 3.14.

| Piece | Choice |
| --- | --- |
| UI | CustomTkinter 5.2.2, dark studio theme |
| Images | Pillow 12.2.0, NumPy 2.4.6 |
| Cutout | rembg 2.0.76 on onnxruntime-directml 1.24.4 |
| Camera | digiCamControl HTTP on a Canon Rebel T6, plus a direct Canon library helper in a child process. Demo mode needs no camera. |
| Printer | DNP DS40, Windows GDI, no print dialog |
| Delivery | Dropbox for the shared show folder and guest links. Email through an SMTP queue. QR codes rendered on the spot. |
| Records | JSON ledgers per day. Optional Google Sheet append for the day report. Square is read for reconciliation. The app does not charge cards. |
| Secrets | Windows Credential Manager. Tokens are not stored in the repo or in `config.json`. |
| Package | PyInstaller, one windowed executable |

The private repo also carries `run_tests.py`, which runs each test script in its own process. Measured on `main` at `c33298b`, before this showcase was added, `wc -l` reports 39,791 lines of application Python in `modules/`, `ui/`, `main.py`, `config.py`, `dpi.py`, `logger.py`, and `startup_check.py`, and 28,262 lines across 79 `test_*.py` scripts plus `testkit.py`.

## How it was built

Bryan Michaels designed the booth workflow and wrote this software himself with AI coding agents. The private repo keeps a long project brief, `CLAUDE.md`, as persistent context for Claude Code: hardware facts, invariants, and what failed on a show day. A change is a real behavior plus a test, not a stub. The agents implement against that brief. The test run, and the next taping, decide whether the change stays.

The brief's history is a sequence of show-day bugs turned into invariants. Examples that are visible in the code shipped here as excerpts: a print file must be exactly 2400×1800; a failed cutout still produces a print; the upload worker runs the sellable file before the archive; JSON state is swapped into place and a locked file is not overwritten with an empty one.

## Scale and usage

These figures are taken from the repository. They are not estimates added for this page.

| Fact | Where it is written |
| --- | --- |
| Latest packaged release named in the project notes: **v1.48**, built 2026-12-02 | `CLAUDE.md` release paragraph |
| Print file **2400×1800** at 300 dpi | `modules/printer.py`, `modules/background.py` |
| DirectML cutout measured at **0.60 s** on the production Radeon, 2026-06-10, model `u2net_human_seg` | `modules/background.py` |
| Live view about **9 fps** through digiCamControl on a Rebel T6 | `README.md` |
| Gallery strip keeps **150** live tiles. The code comment ties that cap to a show day of about **400** shots and to Tk's 32,767 px coordinate limit | `ui/widgets.py` |
| One event folder measured at **19,740 files**, **72.1 GB**, of which **5.3 GB (7%)** was sellable | project notes, file-layout section, 2026-07-28 |
| DS40 landscape full-bleed and the Rebel T6 capture path were exercised on the production hardware | `README.md` |

The app is in use at live Price Is Right tapings. This page does not publish per-show sales, guest counts, or a schedule.

## Code excerpts

`excerpts/` holds four short, shortened copies of production functions. They show the print-size guard, upload priority, the capture fallback, and atomic state saves. Comments that described a particular venue incident were dropped. Behavior matches the source at `c33298b`.

## Screenshots and a one-minute demo

Real booth photos are at the top of this page, in `photos/`. `screenshots/README.md` lists the tablet UI frames rendered here, if any, and the desktop shots that still have to be taken on the booth. `DEMO_SHOTLIST.md` is a 60-second shot list. Use demo photos when filming the UI. Do not film guests.

## What this repository is

This repository is the whole public showcase. It is a fresh public repo with no history from the production project. Do not treat it as a copy of the parent repository. The production repository stays private because it holds guest photos and order records.

A paste-ready project description for applications is in `APPLICATION_BLURB.md`.

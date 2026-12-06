# Screenshots

Nothing in this folder may show a real audience member, a guest name, an email address, a phone number, an order, a payment screen, a secret, or a settings panel with tokens filled in.

Real guest photos from live tapings, published with signed waivers, live in `../photos/`. They are finished booth output, not app UI.

## Captured for this showcase

These two files were rendered from the production tablet page (`modules/tablet_remote.py`) in a headless Chrome window. The server was bound for the capture only, fed eight synthetic JPEGs (flat color and a circle-and-square stand-in, event name `Showcase`, shows AM1 and AM2), and then stopped. No people, no show-day photos, no network delivery.

| File | What it is |
| --- | --- |
| `tablet-gallery-synthetic.png` | The iPad sales grid: show badge, photo number, scope controls. |
| `tablet-photo-synthetic.png` | One synthetic frame open, with Star, Print, and QR code. |

The desktop app was not opened. It needs Windows (GDI printing, the camera stack) and a Tk build that was not available here. The booth shots below are still needed.

## What Bryan should capture

Take these on the real Windows booth, in Demo mode or with a staff photo you have permission to publish. Crop out anything that is not the app. Prefer a windowed or fullscreen frame with no desktop notifications.

1. **Capture station, idle.** The three panels: camera preview, empty or demo canvas, background grid. Handheld mode's placeholder is a useful alternate if that is how the booth is actually run.
2. **Capture station, after one demo shot.** The composited 6×8 frame on the canvas, and the new tile in the gallery strip with its show and number.
3. **Background chooser.** The grid of backdrops with the cutout preview. Use a demo subject, not a guest.
4. **Sales station, All Photos.** One page of demo frames, tiles labeled by show and number, size control visible.
5. **Present view.** One demo photo with the side arrows. Leave print, QR, and email visible only if the addresses and codes are for the demo photo.
6. **Print queue.** A test page or a demo job moving through queued, printing, and done. No guest filenames.
7. **iPad, in the venue or on a bench.** The same tablet page as the synthetic capture, on a real iPad, with demo photos. This replaces the synthetic shots if you want the review to show the device.
8. **QR dialog.** The "photograph this code first" line, generated for a demo photo. Cover or omit the code if it points at a real shared folder.
9. **Day report page.** Generate it from a demo session. The HTML report is the one to shoot. Do not shoot a report from a real taping.
10. **Paper-change dialog** (optional). The guided roll change, with no live guest job names in the queue.

Skip Settings → Secrets entirely. Skip any screen that lists guest emails.

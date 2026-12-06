# Excerpt for the public showcase.
# Shortened from modules/layout.py at commit c33298b.
# Path helpers and the directory-name constants are omitted.
# Priority numbers match modules/sync_queue.py:
#   0 sellable finals and sidecars, 1 retouch layers, 2 camera originals.

SOURCE_DIR = "_source"
BG_SUB = "_work/bg"


def upload_priority(remote_path: str) -> int:
    """Sync-queue priority for an upload, by where the file goes.

    0 = sellable finals and sidecars (the sales station is waiting).
    1 = layers (cutouts, shared backgrounds, the print-fit original
        used for retouching during the show).
    2 = camera originals (archive; nobody is waiting on them).
    """
    rp = str(remote_path).replace("\\", "/")
    name = rp.rsplit("/", 1)[-1]
    if f"/{SOURCE_DIR}/" in rp or "/captures/" in rp:
        return 2
    if (name.endswith("_cutout.png") or name.endswith("_orig.jpg")
            or f"/{BG_SUB}/" in rp or name.endswith("_bg.jpg")):
        return 1
    return 0

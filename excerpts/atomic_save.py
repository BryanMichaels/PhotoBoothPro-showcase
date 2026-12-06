# Excerpt for the public showcase.
# From modules/statefile.py at commit c33298b.
# Logging helpers above this function are omitted.
# `write(tmp)` writes the new bytes. Callers pass the image format
# explicitly, because the temp name is not .jpg or .png.

import os
import threading
import time
from pathlib import Path
from typing import Callable

REPLACE_TRIES = 8
REPLACE_WAIT_S = 0.15


def atomic_save(path, write: Callable[[Path], None]) -> Path:
    """Call write(tmp) with a temp path in the same folder, then swap it
    in under `path`. On any failure the temp is removed, `path` is left
    as it was, and the error propagates.

    The temp is named `~<name>.<pid>-<thread>.tmp`: not a .jpg or .png
    (the sales watcher and the tablets list those) and in the form the
    sync client does not upload.
    """
    path = Path(path)
    tmp = path.with_name(
        f"~{path.name}.{os.getpid()}-{threading.get_ident()}.tmp")
    try:
        write(tmp)
        for attempt in range(REPLACE_TRIES):
            try:
                os.replace(tmp, path)
                break
            except PermissionError:
                if attempt + 1 == REPLACE_TRIES:
                    raise
                time.sleep(REPLACE_WAIT_S)
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise
    return path

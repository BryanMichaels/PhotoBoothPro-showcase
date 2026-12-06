# Code excerpts

Shortened copies for review. Each file names the production module it came from, at commit `c33298b` on the private repo. They are not a build of PhotoBooth Pro, and they are not a license to the rest of the source.

Dropped on purpose: venue incident notes, host names, paths that only matter on the booth machines, and anything that could identify a guest. The control flow is the production control flow.

| File | Production source | What it shows |
| --- | --- | --- |
| `print_size.py` | `modules/printer.py` | A print file must be 2400×1800 before it can be sent. |
| `upload_priority.py` | `modules/layout.py` | The sellable photo outranks the cutout, which outranks the camera original. |
| `capture_fallback.py` | `ui/main_window.py` | A failed cutout or composite still writes a print of the original. |
| `atomic_save.py` | `modules/statefile.py` | Photos and JSON state move into place by rename. A failed write leaves the previous file. |

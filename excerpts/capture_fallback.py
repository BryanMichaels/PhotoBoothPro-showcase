# Excerpt for the public showcase.
# A portion of CaptureWorkflow in ui/main_window.py at commit c33298b.
# The method around this block assigns the sequence number, saves the
# print-fit original, and queues uploads. Those steps are omitted.
# `shot` is the captured RGB image. `cutout` is None when removal failed.

# The capture file is already on disk. Nothing past this point may lose
# the shot: a removal failure downgrades the presentation to the plain
# original and still writes the print.
cutout = None
if bg_entry is not None or want_cutout:
    fit = shot.copy()
    fit.thumbnail((2400, 1800), Image.LANCZOS)
    self._save_fit_original(fit, path.stem)
    cutout = self._attempt_cutout(fit, path.stem)

composited = False
if bg_entry is not None and cutout is not None:
    try:
        bc = BackgroundCompositor()
        bc.load_subject(cutout)
        bc.select_background(bg_entry.filepath)
        final = bc.blend()
        composited = True
    except Exception:
        # A missing backdrop file, or any compositor fault, must not
        # cost the shot. Same fallback as a removal failure.
        cutout = None

if not composited:
    final = editor.crop_to_print(shot)
    if (bg_entry is not None or want_cutout) and cutout is None:
        rec = s.session.tracker.get(path.name)
        if rec is not None:
            rec.background = ""
            rec.bg_fallback = True

final = editor.save_print_set(
    final, print_path, s.session.dir("output"), app_config.Config.load())

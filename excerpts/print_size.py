# Excerpt for the public showcase.
# Shortened from modules/printer.py at commit c33298b.
# The Windows GDI send path is omitted.

PRINT_W_PX = 2400      # 8 in @ 300 dpi
PRINT_H_PX = 1800      # 6 in @ 300 dpi
PRINT_DPI = 300


def validate_print_image(img) -> None:
    """Hard guard: the print file must be exactly 2400x1800 (6x8 @ 300dpi)."""
    if img.size != (PRINT_W_PX, PRINT_H_PX):
        raise ValueError(
            f"Print image is {img.size}, expected ({PRINT_W_PX}, {PRINT_H_PX}). "
            "Run editor.crop_to_print() first."
        )

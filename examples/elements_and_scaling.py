"""Element types, validation, and the resolution-scaling API.

Record element layouts against a reference resolution (og_resolution),
then rescale them to whatever the device actually renders. Runs without
hardware:

    python examples/elements_and_scaling.py
"""

from pymordial import PymordialImage, PymordialPixel, PymordialScreen, PymordialText

# 1. Elements are keyword-only dataclasses with validated fields.
play = PymordialImage(
    label="Play Button",  # stored lowercased: "play button"
    filepath="assets/play.png",
    confidence=0.8,  # must be 0.0-1.0
    position=(960, 540),
    size=(200, 80),
    og_resolution=(1920, 1080),  # the resolution the layout was recorded at
)

hint = PymordialText(
    label="hint",
    element_text="Tap to start",
    # filepath is optional: where a screenshot gets saved for OCR
)

indicator = PymordialPixel(
    label="online_dot",
    pixel_color=(0, 200, 0),  # RGB, each 0-255
    tolerance=15,  # per-channel tolerance, default 0
)

# 2. Screens hold elements by (lowercased) label; duplicates are rejected.
menu = PymordialScreen(name="main_menu")
menu.add_element(play)
menu.add_element(hint)
menu.add_element(indicator)

print("element labels:", sorted(menu.elements))

# 3. Computed geometry (against the recorded og_resolution).
print("region:", play.region)  # (left, top, right, bottom)
print("center:", play.center)  # (cx, cy)

# 4. Scaling: the same layout on a smaller (or larger) screen.
print("scaled_position:", play.scaled_position((1280, 720)))
print("scaled_size:", play.scaled_size((1280, 720)))
print("scaled_region:", play.scaled_region((1280, 720)))
print("scaled_center:", play.scaled_center((1280, 720)))

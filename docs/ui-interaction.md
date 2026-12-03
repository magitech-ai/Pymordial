# UI Interaction

All UI interaction is declared on `PymordialApp`/`PymordialScreen` objects
and executed through the `Controller`.

## Defining Elements

Elements are keyword-only dataclasses. Labels are lowercased on creation.

```python
from pymordial.ui.image import PymordialImage
from pymordial.ui.text import PymordialText
from pymordial.ui.pixel import PymordialPixel

play_btn = PymordialImage(
    label="Play Button",              # stored as "play button"
    filepath="assets/play.png",       # required; template image
    confidence=0.8,                   # required; 0.0–1.0 match threshold
)

username_label = PymordialText(
    label="username",
    element_text="Username",          # stored lowercased; found via OCR
    filepath="screenshots/login.png", # optional; where a screenshot is saved
)

logout_dot = PymordialPixel(
    label="logout_indicator",
    pixel_color=(255, 0, 0),          # RGB, each 0–255
    tolerance=10,                     # per-channel tolerance, default 0
)
```

`PymordialPixel` always uses a `size` of `(1, 1)`. Image and text elements
can carry `position`, `size`, and `og_resolution` (default `(1920, 1080)`).
When `og_resolution` is set, `scaled_position(size)`,
`scaled_size(size)`, `scaled_region(size)`, and `scaled_center(size)`
rescale the recorded layout to the current screen.

## Operations

All operations live on the controller. `None`/`False` returns mean "not
found / not clicked", they do not raise.

- `find_element(element, pymordial_screenshot=None, max_tries=1)` →
  `tuple[int, int] | None` — top-left coordinates of the element, or
  `None` after `max_tries` attempts.
- `click_element(element, times=1, screenshot_img_bytes=None, max_tries=1)`
  → `bool`.
- `click_elements(elements, screenshot_img_bytes=None, max_tries=1)` →
  `bool` — clicks every element in the list.
- `is_element_visible(element, pymordial_screenshot=None, max_tries=None)`
  → `bool`.
- `read_text(image_path, case_sensitive=False, strategy=None)` →
  `list[str]` — OCR the image (path, bytes, or str) and return its lines.
- `check_text(text_to_find, image_path, case_sensitive=False, strategy=None)`
  → `bool`.

```python
coords = controller.find_element(play_btn)
if coords is not None:
    controller.click_element(play_btn)
```

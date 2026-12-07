---
type: UI Specification
title: "Pymordial Core — UI Elements & Perception Abstractions"
description: "UI component hierarchy and perceptual matching abstractions: PymordialElement, PymordialImage, PymordialPixel, PymordialText, and controller-delegated UI operations."
resource: package:pymordial.ui
tags: [pymordial, ui, element, image, pixel, text, template-matching, ocr]
status: stable
generated:
  by: human:IAmNo1Special
  at: 2026-09-16T12:00:00Z
verified:
  - by: human:IAmNo1Special
    at: 2026-09-16T12:00:00Z
sources:
  - id: pymordial-ui-source
    resource: package:pymordial.ui
    title: "Pymordial UI Module"
---

# Pymordial Core — UI Elements & Perception Abstractions

Pymordial models user interface elements declaratively to provide robust visual anchoring, tolerance to animation artifacts, and normalized cross-resolution support.

---

## 1. Element Base (`PymordialElement`)

Every UI element inherits from `PymordialElement`, a keyword-only dataclass:

- **`label`** (`str`, required) — unique identifier, lowercased on creation
- **`position`** (`tuple[int | float, int | float] | None`) — optional (x, y) bounding box coordinates
- **`size`** (`tuple[int | float, int | float] | None`) — optional (width, height)
- **`og_resolution`** (`tuple[int, int] | None`, default `(1920, 1080)`) — original resolution used when defining the element
- **`element_id`** (`str`, auto-generated) — unique instance identifier

Validation: label must be non-empty; position values must be non-negative; size values must be positive; og_resolution values must be positive integers.

Properties:
- **`region`** — `(left, top, right, bottom)` from position and size, or `None`
- **`center`** — center point from position and size, or position if no size

Element instances are compared and hashed by `element_id`, not by label or position.

---

## 2. Element Types

### 2.1 Template Matching (`PymordialImage`)

- **`filepath`** (`str | Path`, required) — absolute path to the template image
- **`confidence`** (`float | int`, required) — match confidence threshold (0.0 to 1.0)
- **`image_text`** (`str | None`, optional) — known text the image contains

### 2.2 Color & Pixel Verification (`PymordialPixel`)

- **`pixel_color`** (`tuple[int, int, int]`, required) — expected RGB color (0-255 each)
- **`tolerance`** (`int`, default `0`) — per-channel color tolerance (0-255)
- Always uses `size = (1, 1)`

### 2.3 Optical Character Recognition (`PymordialText`)

- **`element_text`** (`str`, required) — known text the element contains
- **`filepath`** (`str | Path | None`, optional) — where the element's image will be saved
- **`extract_strategy`** (`PymordialExtractStrategy | None`, optional) — OCR preprocessing strategy

---

## 3. Controller-Delegated Operations

Element objects are passive data blueprints. All UI operations live on `PymordialController`:

- **`find_element(element, pymordial_screenshot=None, max_tries=1)`** → `tuple[int, int] | None` — top-left coordinates of the element, or `None` after `max_tries` attempts
- **`click_element(element, times=1, screenshot_img_bytes=None, max_tries=1)`** → `bool` — finds and clicks the element
- **`click_elements(elements, screenshot_img_bytes=None, max_tries=1)`** → `bool` — clicks the first element found in the list
- **`is_element_visible(element, pymordial_screenshot=None, max_tries=None)`** → `bool` — checks if element is visible (defaults to 1 check)
- **`read_text(image_path, case_sensitive=False, strategy=None)`** → `list[str]` — OCR text from an image path, bytes, or string
- **`check_text(text_to_find, image_path, case_sensitive=False, strategy=None)`** → `bool` — checks if text exists in an image

`None`/`False` returns mean "not found / not clicked" — they do not raise.

---

## 4. Resolution Scaling

`PymordialElement` provides resolution-independent coordinate mapping:

- **`scaled_position(current_resolution)`** — scales position from `og_resolution` to `current_resolution`, axes independently
- **`scaled_size(current_resolution)`** — scales size from `og_resolution` to `current_resolution`
- **`scaled_region(current_resolution)`** — bounding box from scaled position and size
- **`scaled_center(current_resolution)`** — click target from scaled position and size

Stored position, size, and `og_resolution` are never modified by scaling operations.

See also: [Architecture](./architecture.md) and [Device Blueprints](./device_blueprints.md).

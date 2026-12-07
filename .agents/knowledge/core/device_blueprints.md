---
type: Device Specification
title: "Pymordial Core — Device Blueprints & Abstraction Interfaces"
description: "Abstract device blueprints defining driver contracts: PymordialBridgeDevice, PymordialEmulatorDevice, PymordialVisionDevice, and PymordialOCRDevice."
resource: package:pymordial.core.blueprints
tags: [pymordial, blueprints, bridge, emulator, vision, ocr, driver-contracts]
status: stable
generated:
  by: human:IAmNo1Special
  at: 2026-09-16T12:00:00Z
verified:
  - by: human:IAmNo1Special
    at: 2026-09-16T12:00:00Z
sources:
  - id: pymordial-blueprints-source
    resource: package:pymordial.core.blueprints
    title: "Pymordial Core Blueprints"
---

# Pymordial Core — Device Blueprints & Abstraction Interfaces

Pymordial enforces clean inversion of control by specifying driver interfaces through abstract base classes (`blueprints`). Specific hardware backends (physical Android devices via `PymordialDroid` or emulators via `PymordialBlue`) implement these contracts.

---

## Emulator State (`EmulatorState`)

`PymordialEmulatorDevice` carries a `StateMachine` tracking the emulator lifecycle:

| State | Meaning |
|-------|---------|
| `CLOSED` | Emulator process is not active |
| `LOADING` | Emulator has been launched, not yet ready |
| `READY` | Emulator is ready to accept commands |

Valid transitions: `CLOSED → LOADING`, `LOADING → CLOSED`, `LOADING → READY`, `READY → CLOSED`, `READY → LOADING`.

---

## 1. Bridge Device (`PymordialBridgeDevice`)

Defines the low-level communication and input injection channel. All methods are abstract:

- **Lifecycle**: `connect()`, `disconnect()`
- **Command execution**: `run_command()` — executes a raw shell command on the device
- **App management**: `open_app()`, `close_app()`, `is_app_running()`, `show_recent_apps()`
- **Input injection**: `tap()`, `type_text()`, `go_home()`, `press_enter()`, `press_esc()`
- **Display**: `capture_screenshot()`, `start_stream()`, `stop_stream()`, `get_latest_frame()`

---

## 2. Emulator Device (`PymordialEmulatorDevice`)

Abstract interface for controlling emulator software (e.g., BlueStacks). Carries an `EmulatorState` state machine initialized to `CLOSED`:

- `open() -> bool` — opens the emulator software
- `wait_for_load() -> bool` — waits for the emulator to reach a ready state
- `is_ready() -> bool` — checks if the emulator is ready to accept commands
- `close() -> bool` — closes or terminates the emulator software

---

## 3. Vision Device (`PymordialVisionDevice`)

Defines the contract for visual operations such as screen scaling, pixel color checking, and text extraction/finding. All methods are abstract:

- `scale_img_to_screen() -> Any` — scales the reference image to match current screen resolution
- `check_pixel_color() -> bool | None` — verifies if a pixel matches a target color within tolerance
- `where_element() -> tuple[int, int] | None` — finds coordinates of a visual element
- `where_elements() -> tuple[int, int] | None` — finds coordinates of one of multiple visual elements
- `find_text() -> tuple[int, int] | None` — finds coordinates of specific text on screen
- `check_text() -> bool` — checks if specific text is visible
- `read_text() -> list[str]` — reads all text from the current screen

---

## 4. OCR Device (`PymordialOCRDevice`)

Abstract base class for OCR engines. `extract_text` and `find_text` are abstract; `contains_text` and `extract_lines` are concrete:

- `extract_text(image_path: Path \| bytes \| str \| Any) -> str` — extracts text from an image
- `find_text(search_text: str, image_path: Any) -> tuple[int, int] \| None` — finds coordinates of text center
- `contains_text(search_text, image_path) -> bool` — checks if image contains text (case-insensitive)
- `extract_lines(image_path) -> list[str]` — extracts text as non-empty lines

See also: [Architecture](./architecture.md) and [Configuration](./configuration.md).

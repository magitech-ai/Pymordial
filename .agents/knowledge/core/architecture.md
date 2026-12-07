---
type: Architecture Specification
title: "Pymordial Core — Controller, App Lifecycle & State Machine"
description: "Core architectural abstractions of the Pymordial framework: PymordialController coordinator, PymordialApp state machine, and component registry."
resource: package:pymordial.core
tags: [pymordial, core, architecture, controller, app-lifecycle, state-machine, registry]
status: stable
generated:
  by: human:IAmNo1Special
  at: 2026-09-16T12:00:00Z
verified:
  - by: human:IAmNo1Special
    at: 2026-09-16T12:00:00Z
sources:
  - id: pymordial-source
    resource: package:pymordial.core
    title: "Pymordial Core Module"
---

# Pymordial Core — Controller, App Lifecycle & State Machine

The Pymordial Core package establishes the foundational abstractions, driver contracts, and state-aware lifecycle management for game and application automation.

---

## 1. The Controller (`PymordialController`)

The `PymordialController` acts as the central coordinator in the automation pipeline:
- **Device Management**: Houses active device drivers adhering to core blueprints (`PymordialBridgeDevice`, `PymordialVisionDevice`, `PymordialOCRDevice`, `PymordialEmulatorDevice`).
- **Application Registry**: Manages registered `PymordialApp` instances.
- **Input Dispatching**: Exposes `click_coord`, `click_element`, `click_elements`, `find_element`, `is_element_visible`, `read_text`, `check_text` routed to the underlying device bridge.
- **Perception Orchestration**: Coordinates template matching and OCR against the current visual frame.
- **App Lifecycle**: Delegates `open_app()` and `close_app()` to drive `PymordialApp` through its `StateMachine` (CLOSED → LOADING → READY).

---

## 2. App Lifecycle & State Awareness (`PymordialApp`)

Uncontrolled scripts frequently fail by sending inputs before an application is ready. `PymordialApp` wraps target applications in a deterministic `StateMachine`:

```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> LOADING : open()
    LOADING --> READY : ready element detected
    READY --> CLOSED : close()
    LOADING --> CLOSED : launch timeout
    READY --> LOADING : re-validate readiness
```

### Lifecycle States
1. **`CLOSED`**: The target application process is not active or verified.
2. **`LOADING`**: The application has been launched; the system actively monitors the display for designated "Ready Elements" (e.g. title screen, main menu).
3. **`READY`**: Landmark detection confirms the UI is interactive. Automation routines may safely execute actions.

---

## 3. Screen Management (`PymordialScreen`)

- **Screen Abstraction**: Each screen models a distinct graphical state (e.g. Overworld, Inventory, Dialogue).
- **Element Management**: `add_element(element)`, `get_element(label)`, `remove_element(label)` — keyed by element label, raises `ElementNotFoundError` if missing.

See also: [UI Elements](./ui_elements.md) and [Device Blueprints](./device_blueprints.md).
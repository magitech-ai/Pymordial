# Extending Pymordial

Pymordial is an abstract core: it defines the contracts, you implement them
for your platform. There are two extension points — a **Controller** (the
device orchestrator) and **plugins** (cross-cutting components discovered
via entry points).

## Implement a Controller

Inherit from `PymordialController` and implement every abstract method.
The exact signatures (from `pymordial.core.controller`):

```python
from pymordial.core.controller import PymordialController

class MyPlatformController(PymordialController):
    # Required by the framework — resolve plugins (OCR engine, etc.)
    def _resolve_plugin(self, name, default_factory, configure_found_plugin=None): ...

    # Device interaction
    def capture_screen(self) -> bytes | None: ...          # screenshot bytes
    def click_coord(self, coords: tuple[int, int], times: int = 1) -> bool: ...

    # Element operations (find is over coordinates; images via template match)
    def click_element(self, element, times=1, screenshot_img_bytes=None, max_tries=1) -> bool: ...
    def click_elements(self, elements, screenshot_img_bytes=None, max_tries=1) -> bool: ...
    def find_element(self, element, pymordial_screenshot=None, max_tries=1) -> tuple[int, int] | None: ...
    def is_element_visible(self, element, pymordial_screenshot=None, max_tries=None) -> bool: ...

    # App lifecycle
    def open_app(self, app_name: str, package_name: str, timeout: int, wait_time: int) -> bool: ...
    def close_app(self, package_name: str, timeout: int, wait_time: int) -> bool: ...

    # OCR
    def read_text(self, image_path, case_sensitive=False, strategy=None) -> list[str]: ...
    def check_text(self, text_to_find, image_path, case_sensitive=False, strategy=None) -> bool: ...
```

Notes:

- `open_app`/`close_app` take **both** the app name and package name, plus
  explicit `timeout`/`wait_time` — there are no defaults on the ABC, so a
  concrete controller should accept the caller's values (the defaults live
  in the [Configuration Reference](reference/configuration.md)).
- `_resolve_plugin` is how your controller obtains optional plugins (see
  below). Raise or fall back to the `default_factory` as you see fit.
- Registered apps are reachable by dot-notation: after
  `controller.add_app(game)`, `controller.super_game` resolves via
  `__getattr__` (names are sanitized: `-` and spaces become `_`).
- The device blueprints (`PymordialBridgeDevice`, `PymordialVisionDevice`,
  `PymordialEmulatorDevice`, `PymordialOCRDevice`) are the per-device
  contracts your implementation composes — see the
  [Device Reference](reference/devices.md).

## Implement an App

`PymordialApp` is a pure dataclass holding metadata, screens, and a ready
element; the lifecycle methods (`open`, `wait_until_ready`, `close`)
delegate to a controller — see [App Lifecycle](app-lifecycle.md).

## Write a Plugin

Plugins are discovered through the `pymordial.plugins` entry-point group
and must satisfy the `PymordialPlugin` protocol: `name`, `version`,
`initialize(config)`, `shutdown()`.

```python
# my_extension/timings.py
from pymordial.core.plugin import PymordialPlugin
from pymordial.core.registry import PluginRegistry

class TimingPlugin:
    name = "timings"
    version = "1.0.0"

    def initialize(self, config) -> None: ...   # config is a PymordialConfig TypedDict
    def shutdown(self) -> None: ...

# Declare in your package metadata:
#   [project.entry-points."pymordial.plugins"]
#   timings = "my_extension.timings:TimingPlugin"
```

`PluginRegistry.load_from_entry_points()` discovers, protocol-checks, and
initializes every declared plugin (per-plugin failures are logged, not
raised). `shutdown_all()` shuts everything down best-effort and clears the
registry. You can also register instances manually:

```python
registry = PluginRegistry()
registry.register(TimingPlugin())
registry.load_from_entry_points()
registry.list_plugins()   # ["timings", ...]
registry.shutdown_all()
```

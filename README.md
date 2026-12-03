<p align="center">
  <picture>
    <source
      media="(prefers-color-scheme: dark)"
      srcset="https://raw.githubusercontent.com/magitech-ai/.github/main/brand/collateral/readme-banner-dark.svg"
    />
    <source
      media="(prefers-color-scheme: light)"
      srcset="https://raw.githubusercontent.com/magitech-ai/.github/main/brand/collateral/readme-banner-light.svg"
    />
    <img
      alt="Magitech"
      src="https://raw.githubusercontent.com/magitech-ai/.github/main/brand/collateral/readme-banner-light.svg"
      width="100%"
    />
  </picture>
</p>

# Pymordial 🦕

**Extensible Automation Framework for Python**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13+](https://img.shields.io/badge/python-3.13+-blue.svg)](https://www.python.org/downloads/)
[![PyPI](https://img.shields.io/pypi/v/pymordial)](https://pypi.org/project/pymordial/)

Pymordial is a platform-agnostic automation framework that provides a standardized interface for controlling applications on any device. It defines the core contracts (`Controller`, `App`, `Device`) that allow you to build robust, state-aware automation tools for Android, iOS, Windows, or Web.

> **Note:** This is the core framework. For Android/BlueStacks implementation, see [pymordialblue](https://github.com/magitech-ai/PymordialBlue).

---

## 🏗️ Architecture

Pymordial provides the **Blueprints** for automation:

- **`PymordialController`**: The brain. Manages devices, apps, and user inputs (clicks, swipes, text).
- **`PymordialApp`**: The soul. A robust `StateMachine` (CLOSED → LOADING → READY) that tracks app lifecycle.
- **`PymordialElement`**: The eyes. Unified interface for finding UI components via:
    - **Images** (Template Matching)
    - **Text** (OCR)
    - **Pixels** (Color Arrays)
- **`PymordialDevice`**: The body. Abstract interfaces for emulators, bridges (ADB/Win32), and screen processing.

---

## 📦 Installation

```bash
uv add pymordial
```

Or using pip:

```bash
pip install pymordial
```

---

## 🚀 Quick Start: Building a Controller

Pymordial is designed to be extended. Here is how you implement a simple controller for a hypothetical platform.

### 1. Implement the Controller

```python
from pymordial.core.controller import PymordialController

class MyPlatformController(PymordialController):
    """A concrete implementation for MyPlatform."""
    
    def click_coord(self, coords, times=1):
        print(f"Clicking {coords} {times} times on target device...")
        # device_bridge.send_click(coords)
        return True

    def capture_screen(self):
        # return device_bridge.get_screenshot()
        pass
        
    # ... implement other abstract methods ...
```

### 2. Define an App

`PymordialApp` is a **pure data model**. It holds app metadata and screens:

```python
from pymordial.core.app import PymordialApp
from pymordial.core.screen import PymordialScreen
from pymordial.ui.image import PymordialImage

# Create an app with screens and elements
main_menu = PymordialScreen(name="main_menu")
main_menu.add_element(PymordialImage(label="play_button", filepath="assets/play.png", confidence=0.8))

game = PymordialApp(app_name="SuperGame", package_name="com.game")
game.add_screen(main_menu)
```

### 3. Automate!

Once implemented, you get the full power of Pymordial's state machine and element system.

```python
# 1. Setup
controller = MyPlatformController()
controller.add_app(game)  # Register the app

# 2. Operate via Controller (which delegates to BridgeDevice)
controller.open_app("SuperGame", "com.game", timeout=60, wait_time=10)

# 3. Find and Click Elements
play_button = game.get_screen("main_menu").get_element("play_button")
if controller.is_element_visible(play_button):
    controller.click_element(play_button)
```

---

## ⚙️ Configuration

Pymordial ships package defaults in `src/pymordial/configs.yaml` and loads them via `get_config()`. To customize, create a `pymordial_config.yaml` at your project root — it is deep-merged over the package defaults, so you only need to override the keys you care about.

The full schema:

```yaml
# pymordial_config.yaml (all keys optional; shown with package defaults)
app:
  action_timeout: 60        # seconds an app launch/close may take
  action_wait_time: 10      # seconds to wait after launch before checks
  ready_check_max_tries: 3  # retries when polling the ready element
  close_wait_time: 1        # seconds to wait after close

element:
  default_confidence: 0.7   # default template-match confidence
  pixel_size: [1, 1]        # default capture size for pixel elements

controller:
  default_click_times: 1    # clicks per click_element call
  default_max_tries: 2      # retries when finding/clicking elements
  click_coord_times: 1      # clicks per click_coord call
```

Read the merged configuration programmatically:

```python
from pymordial.utils.config import get_config

cfg = get_config()  # PymordialConfig is a TypedDict
print(cfg["app"]["action_timeout"])  # 60
```

---

## 🤝 Contributing

1.  Fork the repository.
2.  Create a feature branch.
3.  Format your changes (`uv run black src/ tests/` and `uv run isort src/ tests/`).
4.  Submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

# Configuration Reference

Pymordial loads a YAML configuration with package defaults plus an optional
user override, exposed through `get_config()`. The merged result is a
`PymordialConfig` TypedDict — access it like a dict.

## Loading

1. Package defaults are read from `src/pymordial/configs.yaml` (tracked in
   git, always present).
2. If a `pymordial_config.yaml` exists in the **current working directory**,
   it is deep-merged over the defaults — you only override the keys you care
   about.
3. `get_config()` validates the merged result and caches it for subsequent
   calls.

Raises `FileNotFoundError` if the package defaults are missing and
`ValueError` if a required section (`app`, `element`, `controller`) is
absent after merging.

## Schema

### `app` — `AppConfig`

| Key | Type | Default | Meaning |
|---|---|---|---|
| `action_timeout` | `int` | `60` | Seconds an app launch/close may take |
| `action_wait_time` | `int` | `10` | Seconds to wait after launch before checks |
| `ready_check_max_tries` | `int` | `3` | Retries when polling the ready element |
| `close_wait_time` | `int` | `1` | Seconds to wait after close |

### `element` — `ElementConfig`

| Key | Type | Default | Meaning |
|---|---|---|---|
| `default_confidence` | `float` | `0.7` | Default template-match confidence |
| `pixel_size` | `list[int]` | `[1, 1]` | Default capture size for pixel elements |

### `controller` — `ControllerConfig`

| Key | Type | Default | Meaning |
|---|---|---|---|
| `default_click_times` | `int` | `1` | Clicks per `click_element` call |
| `default_max_tries` | `int` | `2` | Retries when finding/clicking elements |
| `click_coord_times` | `int` | `1` | Clicks per `click_coord` call |

## Usage

```yaml
# pymordial_config.yaml — override only what you need
app:
  action_timeout: 120
```

```python
from pymordial.utils.config import get_config

cfg = get_config()  # PymordialConfig is a TypedDict
cfg["app"]["action_timeout"]  # 120
cfg["element"]["default_confidence"]  # 0.7 (package default)
```

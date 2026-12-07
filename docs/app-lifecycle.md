# App Lifecycle

Pymordial builds reliability through state awareness.

## State Machine

Every `PymordialApp` carries a `StateMachine` over `AppState`. The valid
transitions are:

| From | Allowed next states |
|---|---|
| `CLOSED` | `LOADING` |
| `LOADING` | `CLOSED`, `READY` |
| `READY` | `CLOSED`, `LOADING` |

Anything else raises `PymordialStateError` (which also subclasses
`ValueError`, so existing `except ValueError` handlers keep working). This
prevents scripts from interacting with an app before it is ready. Calling
`open()` on an app that is already `READY` re-validates readiness instead:
it transitions back to `LOADING` and re-polls the ready element, so a script
never assumes an app is ready without a fresh check.

## The lifecycle helpers

`PymordialApp` drives the transitions for you through the controller:

- **`app.open(controller, timeout=60, wait_time=10)`** — launches the app via
  the controller, transitions `CLOSED → LOADING`, then polls the app's
  `ready_element`. When the element becomes visible the state becomes
  `READY` and `open()` returns `True`. If the ready element never appears,
  the app **stays in `LOADING`** and `open()` returns `False`.
- **`app.wait_until_ready(controller, timeout=60, interval=0.5)`** — polls
  the ready element without launching. Returns `False` immediately if there
  is no ready element or the app is not in `LOADING`. Because a timeout
  leaves the app in `LOADING`, you can call it again to retry the wait
  without relaunching the app.
- **`app.close(controller, timeout=60, wait_time=1)`** — closes the app via
  the controller and transitions back to `CLOSED`. Valid from `LOADING`
  and `READY`.

```python
game = PymordialApp(
    app_name="SuperGame",
    package_name="com.game",
    ready_element=PymordialImage(label="main_menu", filepath="assets/menu.png", confidence=0.8),
)

if not game.open(controller):
    # still LOADING — wait again without relaunching
    if game.wait_until_ready(controller, timeout=30):
        ...
game.close(controller)
```

## Reading the state

The state machine is an attribute of the app:

```python
game.app_state.current_state        # <AppState.READY: 3>
```

You can also register `on_enter`/`on_exit` callbacks per state via
`game.app_state.register_handler(...)` — see
[Extending Pymordial](extending-pymordial.md).

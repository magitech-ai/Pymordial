# Exceptions Reference

All exceptions derive from `PymordialError`.

| Exception | Raised by | Meaning |
|---|---|---|
| `PymordialStateError` | `StateMachine.transition_to` on an invalid transition | Also subclasses `ValueError` for backward compatibility |
| `ElementNotFoundError` | `PymordialScreen.get_element`, `remove_element` | No element with that label |
| `ScreenNotFoundError` | `PymordialApp.get_screen`, `remove_screen` | No screen with that name |
| `PymordialEmulatorError` | *implementers* | Emulator startup/state/ADB issues |
| `PymordialAppError` | *implementers* | App install/state/interaction issues |
| `PymordialConnectionError` | *implementers* | Device connection failures |
| `PymordialTimeoutError` | *implementers* | Operation timeouts |

The four *implementer* exceptions are part of the framework contract: the
abstract core never raises them, but concrete platform implementations
(such as PymordialBlue) are expected to raise them for those conditions.

Dataclass validation (elements, apps, screens) raises standard
`TypeError` / `ValueError`; configuration loading raises
`FileNotFoundError` (package defaults missing) and `ValueError` (required
section missing).

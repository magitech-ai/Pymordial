# Utils Reference

Small helpers shipped with the core.

## Config loading

`get_config()` and the configuration schema are documented in the
[Configuration Reference](configuration.md).

## Stream reader

A file-like object backed by a bounded queue — lets consumers `read()`
from a producer feeding a `queue.Queue` (e.g. process output streaming),
with a read timeout instead of blocking forever.

::: pymordial.utils.PymordialStreamReader

## Validation helpers

::: pymordial.utils.validate_and_convert_int

::: pymordial.utils.log_property_setter

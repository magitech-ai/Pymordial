"""Write, register, and shut down a Pymordial plugin.

Plugins satisfy the PymordialPlugin protocol (name, version,
initialize(config), shutdown()) and can either be registered manually or
discovered via the 'pymordial.plugins' entry-point group. Runs without
hardware:

    python examples/plugin.py
"""

from pymordial import PymordialApp, PymordialScreen
from pymordial.core.plugin import PymordialPlugin
from pymordial.core.registry import PluginRegistry
from pymordial.utils.config import get_config


class TimingPlugin:
    """Logs how long app lifecycle calls take."""

    name = "timings"
    version = "1.0.0"

    def initialize(self, config) -> None:
        # config is the merged PymordialConfig TypedDict (see the
        # Configuration Reference) — read defaults from it if you need them.
        self.timeouts = config["app"]
        print(
            f"[{self.name}] initialized (action_timeout={self.timeouts['action_timeout']}s)"
        )

    def shutdown(self) -> None:
        print(f"[{self.name}] shut down")


def main() -> None:
    # A plugin that also satisfies the runtime-checkable protocol:
    assert isinstance(TimingPlugin(), PymordialPlugin)

    registry = PluginRegistry(config=get_config())

    # 1. Manual registration (duplicate names overwrite with a warning).
    registry.register(TimingPlugin())

    # 2. Entry-point discovery: any installed package declaring
    #      [project.entry-points."pymordial.plugins"]
    #    is loaded, protocol-checked, and initialized. Failures are logged,
    #    not raised.
    registry.load_from_entry_points()

    print("registered plugins:", registry.list_plugins())

    # 3. Best-effort shutdown of everything; clears the registry.
    registry.shutdown_all()
    print("after shutdown:", registry.list_plugins())

    # Plugins are just components — combine them freely with the rest:
    app = PymordialApp(app_name="SuperGame")
    app.add_screen(PymordialScreen(name="main_menu"))
    print(f"app {app.app_name!r} ({app.app_id}) ready for a controller")


if __name__ == "__main__":
    main()

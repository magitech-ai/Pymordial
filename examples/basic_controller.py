"""Minimal end-to-end example: implement a controller, register an app,
and drive it through its lifecycle.

Runs without any hardware — the controller fakes a device whose "screen"
contains whatever elements you mark as visible. Run with:

    python examples/basic_controller.py
"""

from pymordial import PymordialApp, PymordialController, PymordialImage, PymordialScreen


class FakeController(PymordialController):
    """A controller for a fake device that considers every element visible."""

    def capture_screen(self) -> bytes | None:
        return b"fake-screenshot"

    def click_coord(self, coords: tuple[int, int], times: int = 1) -> bool:
        print(f"    click at {coords} x{times}")
        return True

    def click_element(
        self, element, times=1, screenshot_img_bytes=None, max_tries=1
    ) -> bool:
        coords = self.find_element(element)
        if coords is None:
            return False
        return self.click_coord(coords, times)

    def click_elements(self, elements, screenshot_img_bytes=None, max_tries=1) -> bool:
        return all(
            self.click_element(e, times=1, max_tries=max_tries) for e in elements
        )

    def find_element(
        self, element, pymordial_screenshot=None, max_tries=1
    ) -> tuple[int, int] | None:
        if element.position is not None:
            return (int(element.position[0]), int(element.position[1]))
        return (0, 0)

    def is_element_visible(
        self, element, pymordial_screenshot=None, max_tries=None
    ) -> bool:
        return True

    def open_app(
        self, app_name: str, package_name: str, timeout: int, wait_time: int
    ) -> bool:
        print(f"    launch {package_name!r} (timeout={timeout}s, wait={wait_time}s)")
        return True

    def close_app(self, package_name: str, timeout: int, wait_time: int) -> bool:
        print(f"    close {package_name!r}")
        return True

    def read_text(self, image_path, case_sensitive=False, strategy=None) -> list[str]:
        return ["WELCOME TO THE FAKE DEVICE"]

    def check_text(
        self, text_to_find: str, image_path, case_sensitive=False, strategy=None
    ) -> bool:
        return text_to_find.lower() in " ".join(self.read_text(image_path)).lower()

    def _resolve_plugin(self, name, default_factory, configure_found_plugin=None):
        return default_factory()


def main() -> None:
    # 1. Define the app: a screen, an element, and the element that marks
    #    "the app is ready to use".
    menu = PymordialScreen(name="main_menu")
    menu.add_element(
        PymordialImage(label="play_button", filepath="assets/play.png", confidence=0.8)
    )

    game = PymordialApp(
        app_name="SuperGame",
        package_name="com.game",
        ready_element=PymordialImage(
            label="main_menu", filepath="assets/menu.png", confidence=0.9
        ),
    )
    game.add_screen(menu)

    # 2. Register and operate via dot-notation access.
    controller = FakeController()
    controller.add_app(game)
    print("registered apps:", controller.list_apps())

    # 3. Lifecycle: open() -> LOADING -> (ready element visible) -> READY.
    if game.open(controller):
        print("state after open:", game.app_state.current_state)
    else:
        # Still LOADING — wait_until_ready() can be retried without relaunching.
        game.wait_until_ready(controller, timeout=30)
        print("state after waiting:", game.app_state.current_state)

    # 4. Interact with elements by label.
    play_button = game.get_screen("main_menu").get_element("play_button")
    print("visible:", controller.is_element_visible(play_button))
    controller.click_element(play_button)

    # 5. Tear down.
    game.close(controller)
    print("state after close:", game.app_state.current_state)


if __name__ == "__main__":
    main()

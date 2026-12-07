
import time
from pathlib import Path

from playwright.sync_api import (
    sync_playwright,
    TimeoutError as PlaywrightTimeoutError,
    Error as PlaywrightError,
)
from smolagents import tool


PROFILE_DIR = Path(__file__).resolve().parent.parent / "browser_data"


class BrowserController:

    def __init__(
        self,
        start_url,
        input_selector,
        response_selector,
        send_selector=None,
        busy_selector=None,
        timeout=120,
        stable_seconds=1.0,
    ):
        self.start_url = start_url
        self.input_selector = input_selector
        self.response_selector = response_selector
        self.send_selector = send_selector
        self.busy_selector = busy_selector
        self.timeout = timeout
        self.stable_seconds = stable_seconds

        self.playwright = None
        self.context = None
        self.page = None

    def start(self):
        """Open the browser or reuse the current session."""

        if self.context and self.page and not self.page.is_closed():
            return

        self.close()
        PROFILE_DIR.mkdir(parents=True, exist_ok=True)

        self.playwright = sync_playwright().start()

        self.context = self.playwright.chromium.launch_persistent_context(
            user_data_dir=str(PROFILE_DIR),
            channel="chrome",
            headless=False,
        )

        self.page = (
            self.context.pages[0]
            if self.context.pages
            else self.context.new_page()
        )

        if self.page.url == "about:blank":
            self.page.goto(
                self.start_url,
                wait_until="domcontentloaded",
            )

    def _send(self, prompt):
        """Enter and submit a message."""

        box = self.page.locator(self.input_selector).first

        box.wait_for(state="visible", timeout=15000)
        box.fill(prompt)

        if self.send_selector:
            self.page.locator(self.send_selector).click()
        else:
            box.press("Enter")

    def _wait_for_reply(self, previous_count, previous_text):
        """Wait for new response text and detect when it settles."""

        self.page.wait_for_function(
            """({selector, count, oldText}) => {
                const messages = document.querySelectorAll(selector);

                if (messages.length > count) {
                    const text = messages[messages.length - 1].innerText.trim();
                    return text.length > 0;
                }

                const last = messages[messages.length - 1];
                return last &&
                    last.innerText.trim() !== "" &&
                    last.innerText.trim() !== oldText;
            }""",
            arg={
                "selector": self.response_selector,
                "count": previous_count,
                "oldText": previous_text,
            },
            timeout=self.timeout * 1000,
            polling=100,
        )

        reply = self.page.locator(self.response_selector).last

        # If the website exposes a generation indicator, use it.
        if self.busy_selector:
            busy = self.page.locator(self.busy_selector).first

            if busy.is_visible():
                busy.wait_for(
                    state="hidden",
                    timeout=self.timeout * 1000,
                )
                return reply.inner_text().strip()

        # Otherwise, wait until the response text stabilizes.
        deadline = time.monotonic() + self.timeout
        previous = ""
        stable_since = time.monotonic()

        while time.monotonic() < deadline:
            current = reply.inner_text().strip()

            if current != previous:
                previous = current
                stable_since = time.monotonic()

            elif current and time.monotonic() - stable_since >= self.stable_seconds:
                return current

            self.page.wait_for_timeout(100)

        raise PlaywrightTimeoutError("Response did not finish in time.")

    def ask(self, prompt):
        """Send a prompt and return the response."""

        try:
            self.start()

            messages = self.page.locator(self.response_selector)
            previous_count = messages.count()

            previous_text = (
                messages.last.inner_text().strip()
                if previous_count
                else ""
            )

            self._send(prompt)

            return self._wait_for_reply(
                previous_count,
                previous_text,
            )

        except PlaywrightTimeoutError as exc:
            return f"TIMEOUT: {exc}"

        except PlaywrightError as exc:
            return f"BROWSER ERROR: {exc}"

    def close(self):
        """Close the browser and release resources."""

        if self.context:
            try:
                self.context.close()
            except PlaywrightError:
                pass

        if self.playwright:
            try:
                self.playwright.stop()
            except PlaywrightError:
                pass

        self.context = None
        self.playwright = None
        self.page = None


# Configure this for a website that permits automation.
browser = BrowserController(
    start_url="https://chatgpt.com",
    input_selector="#prompt",
    response_selector=".assistant-message",
    send_selector="#send",
    timeout=10,
    stable_seconds=0.5,
)

@tool
def ask_website(prompt: str) -> str:
    """
    Send a prompt to a permitted website through a visible browser.

    Args:
        prompt: The message to send.

    Returns:
        The website's response.
    """
    return browser.ask(prompt)

if __name__ == "__main__":

    try:
        print("Starting browser test...")

        result = browser.ask(
            "Reply with exactly this sentence and nothing else: "
            "Browser automation test successful."
        )

        print("\n--- TEST RESULT ---")
        print(result)

    finally:
        browser.close()
        print("\nBrowser closed.")
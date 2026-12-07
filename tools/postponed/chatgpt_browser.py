import time
from pathlib import Path

from playwright.sync_api import (
    sync_playwright,
    TimeoutError as PlaywrightTimeoutError,
    Error as PlaywrightError,
)
from smolagents import tool

PROFILE_DIR = Path(__file__).resolve().parent.parent / "browser_data"


class ChatGPTBrowser:

    def __init__(self):
        self.playwright = None
        self.context = None
        self.page = None

    def start(self):
        """Start Chrome or reuse the existing browser session."""
        if self.context is not None:
            try:
                if self.page is None or self.page.is_closed():
                    self.page = (
                        self.context.pages[0]
                        if self.context.pages
                        else self.context.new_page()
                    )
                return
            except PlaywrightError:
                self.close()

        PROFILE_DIR.mkdir(parents=True, exist_ok=True)
        self.playwright = sync_playwright().start()

        self.context = self.playwright.chromium.launch_persistent_context(
            user_data_dir=str(PROFILE_DIR),
            channel="chrome",
            headless=False,
            ignore_default_args=["--enable-automation"],
            args=[
                "--disable-blink-features=AutomationControlled",
            ],
            no_viewport=True,
        )

        self.context.add_init_script(
            "Object.defineProperty(navigator, 'webdriver', {get: () => undefined})"
        )

        self.page = (
            self.context.pages[0]
            if self.context.pages
            else self.context.new_page()
        )

        current_url = self.page.url or ""
        if "chatgpt.com" not in current_url:
            self.page.goto("https://chatgpt.com", wait_until="domcontentloaded")

    def _find_prompt_box(self):
        """Return the first visible ChatGPT input locator, or None."""
        candidates = [
            self.page.locator("#prompt-textarea"),
            self.page.locator('div[contenteditable="true"][id="prompt-textarea"]'),
            self.page.locator('div.ProseMirror[contenteditable="true"]'),
            self.page.locator("textarea"),
        ]
        for loc in candidates:
            try:
                if loc.first.is_visible():
                    return loc.first
            except PlaywrightError:
                continue
        return None

    def _wait_for_manual_clear(self, timeout_seconds: int = 180):
        """Pause until the chat input appears so you can pass checks manually."""
        deadline = time.monotonic() + timeout_seconds

        while time.monotonic() < deadline:
            if self.page.is_closed():
                raise PlaywrightError("Browser page was closed while waiting.")

            box = self._find_prompt_box()
            if box is not None:
                return box

            try:
                self.page.wait_for_timeout(400)
            except PlaywrightError as exc:
                raise PlaywrightError("Browser closed while waiting for chat input.") from exc

        raise PlaywrightTimeoutError("Timed out waiting for ChatGPT input box.")

    def _click_send(self, prompt_box):
        """Click the enabled send button if found, otherwise press Enter."""
        send_candidates = [
            self.page.locator('button[data-testid="send-button"]'),
            self.page.locator('button[aria-label="Send prompt"]'),
            self.page.locator('button[aria-label*="Send"]'),
            self.page.locator('form button[type="submit"]'),
        ]

        deadline = time.monotonic() + 5
        while time.monotonic() < deadline:
            for btn in send_candidates:
                try:
                    count = btn.count()
                    for i in range(count):
                        target = btn.nth(i)
                        if target.is_visible() and target.is_enabled():
                            target.click()
                            self.page.wait_for_timeout(250)
                            return True
                except PlaywrightError:
                    continue
            self.page.wait_for_timeout(120)

        prompt_box.click()
        self.page.keyboard.press("Enter")
        return False

    def _insert_multiline_text(self, text: str):
        """Insert text while preserving line breaks using Shift+Enter."""
        lines = text.splitlines()
        if not lines:
            lines = [text]

        for idx, line in enumerate(lines):
            if line:
                self.page.keyboard.insert_text(line)
            if idx < len(lines) - 1:
                self.page.keyboard.press("Shift+Enter")

    def _type_and_send(self, prompt_box, prompt: str):
        """Insert code or multi-line prompts cleanly and submit."""
        prompt_box.click()
        self.page.wait_for_timeout(100)

        self.page.keyboard.press("Control+a")
        self.page.keyboard.press("Backspace")
        self.page.wait_for_timeout(80)

        self._insert_multiline_text(prompt)
        self.page.wait_for_timeout(200)

        self._click_send(prompt_box)

        # Fallback if text remained in input box
        self.page.wait_for_timeout(300)
        try:
            current_text = prompt_box.inner_text().strip()
            if current_text:
                if not self._click_send(prompt_box):
                    prompt_box.click()
                    self.page.keyboard.press("Enter")
        except PlaywrightError:
            pass

    def _get_latest_reply_text(self) -> str:
        """Extract text from the latest assistant response element on the page."""
        selectors = [
            "div.temL2304.fdCmoCjM.eHl_0FcG",
            '[data-message-author-role="assistant"]',
            'article[data-testid^="conversation-turn"]',
            "main article",
        ]

        for sel in selectors:
            try:
                loc = self.page.locator(sel)
                if loc.count() > 0:
                    text = loc.last.inner_text().strip()
                    if text:
                        return text
            except PlaywrightError:
                continue

        return ""

    def ask(self, prompt: str) -> str:
        """Send a message and retrieve ChatGPT's response."""
        self.start()
        page = self.page

        try:
            prompt_box = self._wait_for_manual_clear(timeout_seconds=180)
        except PlaywrightError as exc:
            return f"Browser session stopped before input was ready: {exc}"
        except PlaywrightTimeoutError:
            return (
                "ChatGPT chat box did not appear within 3 minutes. "
                "Check if Cloudflare is still looping or if you need to finish logging in."
            )

        before_reply = self._get_latest_reply_text()

        # Focus input, insert full text, and submit
        self._type_and_send(prompt_box, prompt)

        # Wait for new/updated reply text to appear
        deadline = time.monotonic() + 120
        got_new_text = False

        while time.monotonic() < deadline:
            current = self._get_latest_reply_text()
            if current and current != before_reply:
                got_new_text = True
                break
            page.wait_for_timeout(200)

        if not got_new_text:
            return (
                "Message was sent, but no new assistant reply text was detected in time."
            )

        # Wait until text stops changing for 0.9 seconds
        previous_text = ""
        stable_since = time.monotonic()

        while time.monotonic() < deadline:
            current_text = self._get_latest_reply_text()
            if current_text != previous_text:
                previous_text = current_text
                stable_since = time.monotonic()
            elif time.monotonic() - stable_since >= 0.9:
                return current_text
            page.wait_for_timeout(200)

        return self._get_latest_reply_text()

    def close(self):
        """Close the persistent browser session cleanly."""
        if self.context is not None:
            try:
                self.context.close()
            except PlaywrightError:
                pass
            self.context = None
            self.page = None

        if self.playwright is not None:
            try:
                self.playwright.stop()
            except PlaywrightError:
                pass
            self.playwright = None


browser = ChatGPTBrowser()


@tool
def ask_chatgpt(prompt: str) -> str:
    """
    Ask ChatGPT a question through a visible Chrome browser.

    Args:
        prompt: The message or task to send to ChatGPT.

    Returns:
        The text of ChatGPT's response.
    """
    return browser.ask(prompt)
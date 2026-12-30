
import re

from playwright.sync_api import expect


class ChatPage:

    def __init__(self, page):
        self.page = page

        self.message_input = page.get_by_role(
            "textbox",
            name="Type your message..."
        )

        # Backward compatibility with existing tests
        self.chat_input = self.message_input

        self.send_button = page.get_by_role(
            "button",
            name="Send"
        )

        self.bot_messages = page.locator(
            ".aptolix-messages-wrapper .message.bot .message-text"
        )

    def open(self, url):
        self.page.goto(url)

    def send_message(self, message):
        previous_count = self.bot_messages.count()

        self.message_input.fill(message)
        self.send_button.click()

        # Wait until at least one new assistant message appears.
        self.page.wait_for_function(
            """previousCount => {
                return document.querySelectorAll(
                    '.aptolix-messages-wrapper .message.bot .message-text'
                ).length > previousCount;
            }""",
            arg=previous_count,
            timeout=30000
        )

        # Wait until the latest message is no longer just a loading indicator.
        response = self.bot_messages.last

        expect(response).to_be_visible()

        expect(response).not_to_have_text(
            re.compile(r"^\s*(?:\.{3}|…)\s*$"),
            timeout=60000
        )

    def latest_response(self):
        response = self.bot_messages.last

        expect(response).to_be_visible()

        expect(response).not_to_have_text(
            re.compile(r"^\s*(?:\.{3}|…)\s*$"),
            timeout=60000
        )

        return response.inner_text()

    def verify_response(self, expected_text):
        response = self.bot_messages.last

        expect(response).to_contain_text(expected_text)

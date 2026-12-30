from playwright.sync_api import Page

class HistoryPage:
    """Optional Page Object; adapt selectors to the authorized AUT."""

    def __init__(self, page: Page):
        self.page = page

    def history_items(self, selector: str = '[data-testid="history-item"]'):
        return self.page.locator(selector)

    def open_history(self, selector: str = '[data-testid="chat-history"]') -> None:
        self.page.locator(selector).click()

import logging

class BasePage:
    """Base Page Object containing common utilities for page actions."""
    
    def __init__(self, page):
        self.page = page
        self.logger = logging.getLogger("TichiAutomation")
        
    def navigate(self, url: str):
        self.logger.info(f"Navigating to URL: {url}")
        self.page.goto(url)
        self.page.wait_for_load_state("networkidle")
        
    def wait_for_selector(self, selector: str, state: str = "visible", timeout: int = 5000):
        try:
            self.page.locator(selector).first.wait_for(state=state, timeout=timeout)
            return True
        except Exception as e:
            self.logger.warning(f"Timeout waiting for selector: {selector} to be {state}. Error: {e}")
            return False
            
    def fill_field(self, selector: str, value: str):
        self.wait_for_selector(selector)
        self.logger.info(f"Filling selector {selector} with value: {value}")
        self.page.fill(selector, value)
        
    def click_element(self, selector: str, force: bool = False):
        self.wait_for_selector(selector)
        self.logger.info(f"Clicking selector: {selector} (force={force})")
        self.page.click(selector, force=force)
        
    def get_text(self, selector: str) -> str:
        if self.wait_for_selector(selector, timeout=3000):
            return self.page.locator(selector).first.inner_text().strip()
        return ""

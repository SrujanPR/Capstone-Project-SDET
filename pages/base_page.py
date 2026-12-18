from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver, timeout=15):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def wait_for_title(self, title):
        try:
            self.wait.until(EC.title_is(title))
            return True
        except TimeoutException:
            return False

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def is_displayed(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def get_value(self, locator):
        return self.find(locator).get_attribute("value")
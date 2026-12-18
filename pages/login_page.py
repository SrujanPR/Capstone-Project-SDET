from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.home_page import HomePage


class LoginPage(BasePage):
    USER_ID_FIELD = (By.NAME, "uid")
    PASSWORD_FIELD = (By.NAME, "password")
    LOGIN_BUTTON = (By.NAME, "btnLogin")
    RESET_BUTTON = (By.NAME, "btnReset")

    def are_ui_elements_present(self):
        return all(
            self.is_displayed(locator)
            for locator in (
                self.LOGIN_BUTTON,
                self.RESET_BUTTON,
                self.USER_ID_FIELD,
                self.PASSWORD_FIELD,
            )
        )

    def enter_credentials(self, user_id, password):
        self.type(self.USER_ID_FIELD, user_id)
        self.type(self.PASSWORD_FIELD, password)

    def get_entered_user_id(self):
        return self.get_value(self.USER_ID_FIELD)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)
        return HomePage(self.driver)

    def login(self, user_id, password):
        self.enter_credentials(user_id, password)
        return self.click_login()
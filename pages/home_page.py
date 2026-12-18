from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    MANAGER_LINK = (By.LINK_TEXT, "Manager")
    NEW_CUSTOMER_LINK = (By.LINK_TEXT, "New Customer")

    def is_manager_link_present(self):
        return self.is_displayed(self.MANAGER_LINK)

    def is_new_customer_link_present(self):
        return self.is_displayed(self.NEW_CUSTOMER_LINK)
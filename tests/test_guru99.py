def test_tc1_validate_home_page_title(login_page, config):
    assert login_page.get_title() == config["home_title"]


def test_tc2_validate_login_page_ui_elements(login_page):
    assert login_page.are_ui_elements_present(), "LOGIN/RESET buttons or UserID/Password fields missing"


def test_tc3_successful_login(login_page, credentials, config):
    user_id, password = credentials

    login_page.enter_credentials(user_id, password)
    assert login_page.get_entered_user_id() == user_id, "User ID was not populated"

    home_page = login_page.click_login()
    assert home_page.wait_for_title(config["manager_title"]), "Login failed - did not reach home screen"


def test_tc4_validate_manager_home_page_title(login_page, credentials, config):
    user_id, password = credentials

    home_page = login_page.login(user_id, password)

    assert home_page.wait_for_title(config["manager_title"])
    assert home_page.get_title() == config["manager_title"]


def test_tc5_validate_home_screen_ui_elements(login_page, credentials, config):
    user_id, password = credentials

    home_page = login_page.login(user_id, password)
    assert home_page.wait_for_title(config["manager_title"]), "Login failed"

    assert home_page.is_manager_link_present(), "'Manager' link missing"
    assert home_page.is_new_customer_link_present(), "'New Customer' link missing"
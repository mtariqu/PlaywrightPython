from pages.login_page import LoginPage


class TestLogin:

    def test_valid_login(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("standard_user", "secret_sauce")

        # Intentional Failure for Screenshot Testing
        assert "inventory.html" in login.current_url()


    def test_invalid_username(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("wrong_user", "secret_sauce")

        assert "Username and password do not match" in login.get_error_message()


    def test_invalid_password(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("standard_user", "wrong_password")

        assert "Username and password do not match" in login.get_error_message()


    def test_invalid_username_password(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("wrong_user", "wrong_password")

        assert "Username and password do not match" in login.get_error_message()


    def test_blank_username(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("", "secret_sauce")

        assert "Username is required" in login.get_error_message()


    def test_blank_password(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("standard_user", "")

        assert "Password is required" in login.get_error_message()


    def test_blank_username_password(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("", "")

        assert "Username is required" in login.get_error_message()


    def test_locked_user(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("locked_out_user", "secret_sauce")

        assert "Sorry, this user has been locked out." in login.get_error_message()


    def test_problem_user(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("problem_user", "secret_sauce")

        assert "inventory.html" in login.current_url()


    def test_performance_glitch_user(self, page):

        login = LoginPage(page)

        login.open_application()

        login.login("performance_glitch_user", "secret_sauce")

        assert "inventory.html" in login.current_url()
        
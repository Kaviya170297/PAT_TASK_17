from logging import exception

from playwright.sync_api import Page, expect

from Pages.loginpage import LoginPage
from Pages.dashboardpage import DashboardPage

username = "kaviyasubramani8181@gmail.com"
password = "Batch@107"

def test_successful_login(page):

    login = LoginPage(page)
    Dashboard = DashboardPage(page)

    try:
        login.open_url()
        login.login(username, password)
        Dashboard.verify_dashboard()
        Dashboard.logout()
        print("Login successful")

    except exception as e:
        print(e)
        assert False

def test_email_password(page):
    login = LoginPage(page)
    login.open_url()
    login.verify_input_boxes()

def test_login_button(page):
    login = LoginPage(page)
    login.open_url()
    login.verify_login_button()

def test_unsuccessful_login(page):
    login = LoginPage(page)
    try:
        login.open_url()
        login.login("kaviyasubramanic8181@gmail.com", "Batch@107")
        login.invalid_login()
        print("Invalid login test passed")

    except exception as e:
        print(e)
        assert False




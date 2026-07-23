from playwright.sync_api import Page, expect


class DashboardPage():

    def __init__(self, page):
        self.page = page

    def verify_dashboard(self):
        expect(self.page).to_have_url("https://v2.zenclass.in/dashboard")

    def logout(self):
        self.page.locator("//img[@id='profile-click-icon']").click()
        self.page.locator("//div[normalize-space()='Log out']").click()
        self.page.wait_for_timeout(3000)
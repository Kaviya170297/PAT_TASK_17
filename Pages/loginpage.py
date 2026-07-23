from playwright.sync_api import Page, expect

class LoginPage():
    def __init__(self, page):
        self.page = page

    def open_url(self):
        self.page.goto("https://v2.zenclass.in/login")
        self.page.wait_for_timeout(2000)

    def login(self, username, password):
        self.page.locator("//input[@placeholder='Enter your mail']").fill(username)
        self.page.locator("//input[@placeholder='Enter your password ']").fill(password)
        self.page.locator("//button[normalize-space()='Sign in']").click()
        self.page.wait_for_timeout(2000)

    def verify_input_boxes(self):
        expect(self.page.locator("//input[@placeholder='Enter your mail']")).to_be_visible()
        expect(self.page.locator("//input[@placeholder='Enter your password ']")).to_be_visible()
        expect(self.page.locator("//input[@placeholder='Enter your mail']")).to_be_visible()

    def verify_login_button(self):
        expect(self.page.locator("//button[normalize-space()='Sign in']")).to_be_visible()

    def invalid_login(self):
        expect(self.page.locator("//p[text()='*Invalid email!']")).to_be_visible()



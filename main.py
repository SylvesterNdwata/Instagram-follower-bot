import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.common.exceptions import ElementClickInterceptedException, TimeoutException

load_dotenv()

def main():
    
    insta_bot = InstaFollower()
    
    insta_bot.login()
    insta_bot.find_followers()
    insta_bot.follow()

class InstaFollower:
    def __init__(self):
        options = webdriver.ChromeOptions()
        options.add_experimental_option("detach", True)
        options.add_argument("--disable-blink-features=AutomationControlled")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)

    def login(self):
        USERNAME = os.environ.get("USERNAME")
        PASSWORD = os.environ.get("PASSWORD")
        bot = self.driver.get("https://www.instagram.com/accounts/login")
        cookies = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//button[text()='Optionale Cookies ablehnen']")))
        cookies.click()
        username = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//input[@type='text']")))
        username.send_keys("thestrongestbenimaru777")
        password = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//input[@type='password']")))
        password.send_keys(PASSWORD)
        # login_button = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//div[@label='Anmelden']")))
        login_button = self.wait.until(ec.element_to_be_clickable((By.CSS_SELECTOR, ".x3nfvp2.x1n2onr6.xh8yej3")))
        login_button.click()
        login_info = self.wait.until(ec.presence_of_element_located((By.XPATH, '//div[text()="Jetzt nicht"]')))
        login_info.click()

    def find_followers(self):
        SIMILAR_ACCOUNT = "mmafighting"
        search_button = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//a[@href='#']")))
        search_button.click()
        search_input = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//input[@placeholder='Suchen']")))
        search_input.send_keys(SIMILAR_ACCOUNT)
        # account = self.wait.until(ec.element_to_be_clickable((By.XPATH, f"//a[@href='/{SIMILAR_ACCOUNT}/']")))
        # account.click()
        
        # accounts = self.wait.until(ec.presence_of_all_elements_located((By.CSS_SELECTOR, ".xmzvs34")))
        # for account in accounts:
        #     account_name = account.find_element(By.CSS_SELECTOR, value=".xvn48i5").get_attribute("href")
        #     print(account_name)
        # try:
        #     account = self.wait.until(ec.element_to_be_clickable((By.XPATH, f"//span[contains(text(), '{SIMILAR_ACCOUNT}')]/ancestor::a")))
        #     account.click()
        # except ElementClickInterceptedException:
        #     print("Element click intercepted. Retrying...")
        #     account = self.wait.until(ec.element_to_be_clickable((By.XPATH, f"//span[contains(text(), '{SIMILAR_ACCOUNT}')]/ancestor::a")))
        #     self.driver.execute_script("arguments[0].click();", account)
            
        account = self.wait.until(ec.element_to_be_clickable((By.XPATH, f"//span[contains(text(), '{SIMILAR_ACCOUNT}')]/ancestor::a")))
        safe_click(self.driver, account)

    def follow(self):
        following = self.wait.until(ec.element_to_be_clickable((By.XPATH, "//span[contains(text(), 'Gefolgt')]/ancestor::a")))
        following.click()
        
        scrollable_popup = self.wait.until(ec.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[@class='x6nl9eh x1a5l9x9 x7vuprf x1mg3h75 x1lliihq x1iyjqo2 xs83m0k xz65tgg x1rife3k x1n2onr6']")))
        
        scroll_times = 5
        
        for i in range(scroll_times):
            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight", scrollable_popup)
            time.sleep(2)
        
        follow_buttons = self.wait.until(ec.presence_of_all_elements_located((By.XPATH, "//div[text()='Folgen']/ancestor::button")))
        for button in follow_buttons:
            try:
                safe_click(self.driver, button)
                time.sleep(2)
            except TimeoutException:
                continue
        pass

def safe_click(driver, element):
    try:
        element.click()
    except ElementClickInterceptedException:
        print("Element click intercepted. Trying JS click...")
        driver.execute_script("arguments[0].click();", element)
main()
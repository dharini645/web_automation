import os
import time
from selenium import webdriver
from dotenv import load_dotenv
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException

load_dotenv()


class InstaFollower:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)

        self.wait = WebDriverWait(self.driver, 10)

    def login(self):
        self.driver.get(os.getenv("LOGIN_URL"))

        email = self.wait.until(
            EC.presence_of_element_located((By.ID, "username"))
        )
        email.send_keys(os.getenv("LOGIN_URL"))

        password = self.wait.until(
            EC.presence_of_element_located((By.ID,'password'))
        )
        password.send_keys(os.getenv("PASSWORD"))

        log_in_button = self.wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, 'naan-btn-primary'))
        )
        log_in_button.click()

        login_save_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, "//*[@id='popup-save-login']/div/div[2]"))
        )
        login_save_button.click()

        notification_button =self.wait.until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="popup-notifications"]/div/button[2]'))
        )
        notification_button.click()

    def find_followers(self):
        search_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/nav/button'))
        )
        search_button.click()

        search_intput = self.wait.until(
            EC.presence_of_element_located((By.XPATH, '/html/body/aside/div[2]/input'))
        )
        search_intput.send_keys(os.getenv("SIMILAR_ACCOUNT"))

        similar_acc = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/aside/div[4]/a/div/div[2]'))
        )
        similar_acc.click()

        followers = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/main/header/div[2]/div[2]/span[2]/a'))
        )
        followers.click()


    def follow(self):

        scroll_box = self.driver.find_element(
            By.CSS_SELECTOR,
            ".followers-scroll._aano"
        )

        for _ in range(20):
            followers = self.driver.find_elements(By.CLASS_NAME, 'naan-follower-row')

            for follower in followers:
                try:
                    follower_button = follower.find_element(
                        By.CLASS_NAME,
                        "naan-follow-btn"
                    )

                    if follower_button.text == "Follow":
                        follower_button.click()
                        time.sleep(1)

                except ElementClickInterceptedException:
                    cancel_button = self.wait.until(
                        EC.element_to_be_clickable((By.XPATH, '/html/body/div[6]/div/button[2]'))
                    )
                    cancel_button.click()

                except Exception:
                    pass
            self.driver.execute_script(
                "arguments[0].scrollTop = arguments[0].scrollHeight;",
                scroll_box,
            )

            time.sleep(2)


instagram_follower_bot = InstaFollower()
instagram_follower_bot.login()
instagram_follower_bot.find_followers()
instagram_follower_bot.follow()
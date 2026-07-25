import time
import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv()

PROMISED_DOWN = 1000
PROMISED_UP = 1000

class InternetSpeedTwitterBot:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)

        self.driver = webdriver.Chrome(options=chrome_options)
        self.driver.maximize_window()

        self.wait = WebDriverWait(self.driver, 10)

        self.down = 0
        self.up = 0

        self.message = ""

        # self.all_windows = self.driver.window_handles


    def get_internet_speed(self):
        self.driver.get(os.getenv("SPEED_TEST_URL"))

        # speed_test_window = self.driver.current_window_handle

        go_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH,'//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[2]/button'))
        )
        go_button.click()

        time.sleep(40)

        self.down = self.wait.until(
            EC.presence_of_element_located((By.XPATH,'//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[2]/div[2]/div[1]/div[1]/div/h3'))
        ).text
        print(f"down:{self.down}")

        self.up = self.wait.until(
            EC.presence_of_element_located((By.XPATH,'//*[@id="root"]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div/div[2]/div[2]/div[1]/div[2]/div/h3'))
        ).text
        print(f"up:{self.up}")

        self.message = f"Hey Internet Provider, why is my internet speed {self.down} down/{self.up} up When I pay for 200 down/150up"

    def tweet_at_provider(self):
        self.driver.get(os.getenv("Y_LOGIN_URL"))

        email_input = self.wait.until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="email"]'))
        )
        email_input.send_keys(os.getenv("Y_EMAIL"))

        password_input = self.wait.until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="password"]'))
        )
        password_input.send_keys(os.getenv("Y_PASSWORD"))

        submit_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/div/div/form/button'))
        )
        submit_button.click()

        post_button = self.wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR,'.y-btn-primary.x-post-cta'))
        )
        post_button.click()

        to_post = self.wait.until(
            EC.presence_of_element_located((By.XPATH, '//*[@id="modal-compose"]'))
        )
        to_post.send_keys(self.message)

        to_post_button = self.wait.until(
            EC.element_to_be_clickable((By.XPATH, '//*[@id="modal-post-btn"]'))
        )
        to_post_button.click()


internet_speed_bot = InternetSpeedTwitterBot()
internet_speed_bot.get_internet_speed()
internet_speed_bot.tweet_at_provider()
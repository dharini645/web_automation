import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://appbrewery.github.io/fake-newsletter-signup/")

first_name = driver.find_element(By.NAME, 'fName')
last_name = driver.find_element(By.NAME, 'lName')
email = driver.find_element(By.NAME, 'email')

first_name.send_keys('Dharini')
last_name.send_keys('R N')
email.send_keys('dharinirn64@gmail.com')

sign_up_button = driver.find_element(By.XPATH, '//*[@id="signup-form"]/button')
sign_up_button.click()

print(first_name.text, last_name.text, email.text)

# beauty = driver.find_element(By.XPATH, '//*[@id="container"]/div/div[1]/div/div/div/div/div/div/div/div/div/div[1]/div/div/div[3]/div/div/div/div/div/div/div/div[5]/div/div/div/a/div/div/div[2]')
# print(beauty.text)

time.sleep(30)
driver.quit()

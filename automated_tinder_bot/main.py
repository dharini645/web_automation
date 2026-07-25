import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.common.exceptions import ElementClickInterceptedException

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://app.100daysofpython.dev/services/tindog/u/IDBNz38Gm-YGGmM9r1jHMUtuiZocFrnw")

wait = WebDriverWait(driver, 5)

original_window = driver.current_window_handle

create_acc_button = driver.find_element(By.CLASS_NAME,'tindog-cta-create')
create_acc_button.click()

facebark_login_button =  wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR,'.btn-facebark.tindog-login-method'))
)
facebark_login_button.click()

time.sleep(2)
all_windows = driver.window_handles
print(all_windows)

driver.switch_to.window(all_windows[1])

email = wait.until(
    EC.presence_of_element_located((By.ID, "email"))
)
email.send_keys("student@test.com")

password = driver.find_element(By.ID, "pass")
password.send_keys("snapchatins")

login_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_button.click()

time.sleep(2)

driver.switch_to.window(original_window)

location_button = driver.find_element(By.CLASS_NAME, "btn-primary")
location_button.click()


enable_button = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "btn-secondary"))
)
enable_button.click()

cookie_button = wait.until(
    EC.element_to_be_clickable((By.CLASS_NAME, "btn-primary"))
)
cookie_button.click()

for _ in range(10):
    try:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(1)
        like_button = driver.find_element(By.CLASS_NAME, "btn-like")
        like_button.click()

    except NoSuchElementException:
        print("Waiting for next dog...")
        time.sleep(2)

    except ElementClickInterceptedException:
        print("Click intercepted!")
        back_to_tindog = wait.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "match-popup-link"))
        )
        back_to_tindog.click()
        time.sleep(10)


time.sleep(40)
driver.quit()
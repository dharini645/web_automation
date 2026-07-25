from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option('detach', True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://en.wikipedia.org/wiki/Main_Page")
# driver.maximize_window()

active_editors = driver.find_element(By.ID,'mwDA')
active_articles = driver.find_element(By.XPATH, '//*[@id="mwDw"]')
print(f"The active Editors are: {active_editors.text}")
print(f"The active articles are: {active_articles.text}")
# active_articles.click()

#Find element by CSS Selector # JUST EXAMPLE
article_count = driver.find_element(By.CSS_SELECTOR, '#articlecount a')
# article_count.click()

#Find element by Link Text
wikiversity = driver.find_element(By.LINK_TEXT, 'Wikiversity')
# wikiversity.click()

#Find the Search <input> by Name
search_button = driver.find_element(By.CSS_SELECTOR,'#p-search a')
search_button.click()

search = driver.find_element(By.NAME, 'search')
search.send_keys('Rasika', Keys.ENTER)






time.sleep(30)
driver.quit()

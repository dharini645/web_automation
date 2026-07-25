from selenium import webdriver
from selenium.webdriver.common.by import By

#To keep the Chrome browser open after opening it
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.python.org/events/")

# price_symbol = driver.find_element(By.CLASS_NAME,"a-price-symbol")
# price_rupees = driver.find_element(By.CLASS_NAME,"a-price-whole")
# print(f"The price is {price_symbol.text} {price_rupees.text}")
#
# bug_link = driver.find_element(By.XPATH,'//*[@id="navFooter"]/div[5]/ul/li[2]/a')
# print(bug_link.text)

title_name = driver.find_elements(By.CLASS_NAME,'event-title')
title_date = driver.find_elements(By.TAG_NAME,'time')

event = {}
i = 0

for  title, date in zip(title_name, title_date):
    # print(title.text, date.text)
    event[i] = {
        'title' : title.text,
        'date': date.text
    }
    i += 1

print(event)







# driver.close()
driver.quit()
from bs4 import BeautifulSoup
import requests
import datetime
import smtplib
import os
from dotenv import load_dotenv

load_dotenv()

response = requests.get(os.getenv("URL"))
data =response.text

soup = BeautifulSoup(data, 'html.parser')
title = soup.title.string
print(title)

product = soup.find('span', class_='a-size-large product-title-word-break')
product_name = ' '.join(product.text.split())
# print(product_name)

price_whole = soup.find(name='span', class_='a-price-whole')
price_fraction = soup.find(name='span', class_='a-price-fraction')
price = float(f"{price_whole.text}{price_fraction.text}")
print(type(price))

# print(os.getenv("SMTP_SERVER"))
message = f"""Subject:Amazon Price Alert!
{product_name} is now {price}
{os.getenv('URL')}"""

while price < 100:
    with smtplib.SMTP(os.getenv("SMTP_ADDRESS"), 587) as connection:
        connection.starttls()
        connection.login(user=os.getenv("EMAIL"), password=os.getenv("PASSWORD"))
        connection.sendmail(from_addr=os.getenv("EMAIL"),
                            to_addrs="dharinirn64@gmail.com",
                            msg=message.encode("utf-8")
                            )
    break


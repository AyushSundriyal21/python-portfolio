import os
import requests
import smtplib
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import lxml
load_dotenv()
user = os.getenv("EMAIL_ADDRESS")
password = os.getenv("EMAIL_PASSWORD")
to_email = "write-your-mail"
header = {
    'Accept-Language': 'write-yours',
    'User-Agent': 'write-yours'
}
link = "https://www.amazon.com/Kadoya-100-Pure-Sesame-Oil/dp/B008K0Y3FK/ref=sr_1_1?sr=8-1"
response = requests.get(url=link,headers=header)
soup = BeautifulSoup(response.text,"html.parser")
# print(soup.prettify())
price_tag = soup.find(name="span",class_="a-offscreen").text
currency = soup.find(name="span",class_="a-price-symbol").text
price = float(price_tag.split(currency)[1])
title = soup.find(name="span",id="productTitle").text
title = " ".join(title.split())
# print(title)
# print(currency)
# print(price)
try:
    with open(f"{title}_lowestPrice",mode="r") as file:
        target_price = float(file.read())
except FileNotFoundError:
    target_price = 1000
if price<target_price:
    with open(f"{title}_lowestPrice",mode="w") as file:
        file.write(str(price))
    with smtplib.SMTP(os.getenv("SMTP_ADDRESS")) as connection:
        connection.starttls()
        connection.login(user=user,password=password)
        connection.sendmail(from_addr=user,to_addrs=to_email,msg=f"Subject: Amazon Price-Alert!\n\n{title} is now {currency} {price}\n{link}")

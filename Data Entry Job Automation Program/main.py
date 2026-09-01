import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import requests

response = requests.get(url="https://appbrewery.github.io/Zillow-Clone/")
soup = BeautifulSoup(response.text,"html.parser")
prices_list = [price.text for price in soup.select("span[data-test='property-card-price']")]
address_list = [address.text for address in soup.select("address[data-test='property-card-addr']")]
property_links = [link.get("href") for link in soup.select("a[data-test='property-card-link']")]
property_links = property_links[::2]

# Formatting Text
for i in range(len(address_list)):
    address_list[i] = " ".join(address_list[i].split()).replace("|","")
for i in range(len(prices_list)):
    prices_list[i] = prices_list[i].replace("1bd","").replace("1 bd","").replace("+","").replace("/mo","")


form_link = "enter-form-link"

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach",True)
driver = webdriver.Chrome(chrome_options)
driver.get(form_link)

for i in range(len(property_links)):
    address_price_link_input = driver.find_elements(By.CSS_SELECTOR, "input[type='text']")
    submit_button = driver.find_element(By.CSS_SELECTOR, "div[role='button']")
    address_price_link_input[0].send_keys(address_list[i])
    address_price_link_input[1].send_keys(prices_list[i])
    address_price_link_input[2].send_keys(property_links[i])
    submit_button.click()
    time.sleep(1)
    driver.find_element(By.LINK_TEXT, "Submit another response").click()
    time.sleep(1)




driver.quit()
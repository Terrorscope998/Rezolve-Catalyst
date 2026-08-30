import csv
from time import sleep

from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://vogacloset.com/uae/en/men/shoes/athletic/")

sleep(2)

products = 10 # No. of products viewed on website

# 1. Find the product links on the main page
product_elements = driver.find_elements(By.CLASS_NAME, "product-card_productc__name__aQIO-")

product_urls = []

for product in product_elements[:products]:
    url = product.get_attribute("href")
    product_urls.append(url)

# print(product_urls)


# 2. Create the CSV
with open("products_database.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow(["brand", "name", "price", "description", "url"])

    # 3. Visit each product
    for url in product_urls:
        driver.get(url)

        sleep(2)

        # Get the HTML after JavaScript has loaded
        soup = BeautifulSoup(driver.page_source, "html.parser")

        # 4. Extract information
        brand = soup.find("div", class_="pdp-title_pdp-title__brand__ir6+s").get_text()

        name = soup.find("h1", class_="pdp-title_pdp-title__name__uirbP").get_text()

        if soup.find("span", class_="price_price__special__PR7n6"):
            price = soup.find("span", class_="price_price__special__PR7n6").get_text()
        else:
            price = soup.find("div", class_="price_price__content__6Kt4c").get_text()

        description_element = soup.find("div", class_="pdp-description_pdp-description__content--highlighted__mwYOA")
        if description_element:
            description = description_element.get_text()
        else:
            description = "No description provided."

        # print(f"brand: {brand}, name: {name}, price:{price}, descrip:{description}")

        # 5. Write to CSV
        writer.writerow([brand, name, price, description, url])


# driver.quit()
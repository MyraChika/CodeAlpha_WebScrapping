import requests

url = "https://books.toscrape.com/"

response = requests.get(url)

print("Website status:", response.status_code)
import requests
from bs4 import BeautifulSoup
url ="https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
first_book = soup.find("h3").find("a")
print("first book:", first_book["title"])


import requests
from bs4 import BeautifulSoup
url ="https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")
for book in books:
    title = book.find("h3").find("a")["title"]
    print(title)

    import requests
from bs4 import BeautifulSoup
url ="https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")
for book in books:
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    print("Book:", title)
    print("price:", price)
    print("------------------------")
    import requests
from bs4 import BeautifulSoup
url ="https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")
for book in books:
    title = book.find("h3").find("a")["title"]
    price = book.find("p", class_="price_color").text
    rating = book.find("p", class_="star-rating")["class"][1]
    availability = book.find("p", class_="instock availability").text.strip()
    print("Book:", title)
    print("price:", price)
    print("Rating", rating)
    print("Availability", availability)
    print("------------------------")

    import requests
from bs4 import BeautifulSoup
url ="https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")
book_data =[]
for book in books:
    title = book.find("h3").find("a")["title"]
    product_url=book.find("h3").find("a")["href"]
    price = book.find("p", class_="price_color").text.strip()
    price=price.replace("Â"," ")
    rating = book.find("p", class_="star-rating")["class"][1]
    availability = book.find("p", class_="instock availability").text.strip()
    book_info={
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Product URL":product_url,
        "Availability": availability}
    
    book_data.append(book_info)
    print(book_data)
    import pandas as pd
# convert our collected data into a dataframe
df=pd.DataFrame(book_data)
# Display the dataset
print(df)
# save the dataset as a CSV file
df.to_csv("books_dataset.csv", index=False,
          encoding="utf-8-sig")
print("Dataset saved sucessfully")

import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin
url ="https://books.toscrape.com/"
response=requests.get(url)
response.raise_for_status()
soup = BeautifulSoup(response.text, "html.parser")
books = soup.find_all("article", class_="product_pod")
book_data =[]
for book in books:
    title = book.find("h3").find("a")["title"]
    relative_url=book.find("h3").find("a")["href"]
    product_url= urljoin(
        "https://books.toscrape.com/",
        relative_url
    )
    price = book.find("p", class_="price_color").text.strip()
    price=price.replace("Â"," ")
    rating = book.find("p", class_="star-rating")["class"][1]
    availability = book.find("p", class_="instock availability").get_text(strip=True)
    product_response = requests.get(product_url)
    product_response.raise_for_status()
    product_soup = BeautifulSoup(
        product_response.text,"html.parser"
    )
    breadcrumb=product_soup.select("ul.breadcrumb li a")
    category =breadcrumb[-1].get_text(strip=True)
    book_info={
                "Title": title,
                "Price": price,
                "Rating": rating,
                "Product URL":product_url,
                "Availability": availability,
                "Product URL": product_url,
                "Category": category}
    book_data.append(book_info)
    print("Book:", title)
    print("Price:", price)
    print("Rating:", rating)
    print("Availability:", availability)
    print("Product URL:", product_url)
    print("Category:", category)
    print("----------------")

df = pd.DataFrame(book_data)
print(df)
df.to_csv("books_dataset.csv", index=False,
          encoding="utf-8-sig")
print("Dataset saved sucessfully")



## Task 2(EDA)



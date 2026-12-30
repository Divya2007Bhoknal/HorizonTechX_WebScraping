import requests
from bs4 import BeautifulSoup
import pandas as pd

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

book_data = []

for page in range(1, 51):

    url = base_url.format(page)
    response = requests.get(url)

    if response.status_code != 200:
        print("Page not found:", page)
        break

    soup = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    for book in books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        rating = book.find("p", class_="star-rating")["class"][1]
        availability = book.find(
            "p", class_="instock availability"
        ).text.strip()

        book_data.append({
            "Book Name": title,
            "Price": price,
            "Rating": rating,
            "Availability": availability
        })

    print("Page completed:", page)

df = pd.DataFrame(book_data)

df.to_csv("books_data.csv", index=False, encoding="utf-8-sig")

print("\nTotal Books Collected:", len(df))
print("Dataset saved successfully!")
print("\nDATA QUALITY CHECK")

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Dataset information
print("\nDataset Shape:")
print(df.shape)

# Dataset summary
print("\nDataset Information:")
print(df.info())
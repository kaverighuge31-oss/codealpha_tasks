
import requests
import pandas as pd
import time

from bs4 import BeautifulSoup
from urllib.parse import urljoin

# --------------------------------------------------
# 1. WEBSITE CONFIGURATION
# --------------------------------------------------

START_URL = "https://books.toscrape.com/catalogue/page-1.html"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; CodeAlphaWebScraper/1.0)"
}

# Convert star ratings into numbers
RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

# --------------------------------------------------
# 2. SCRAPING FUNCTION
# --------------------------------------------------

def scrape_books():

    all_books = []
    current_url = START_URL
    page_number = 1

    session = requests.Session()
    session.headers.update(HEADERS)

    print("=" * 60)
    print("CODEALPHA - WEB SCRAPING PROJECT")
    print("=" * 60)

    while current_url:

        print(f"\nScraping page {page_number}...")

        try:
            response = session.get(current_url, timeout=30)
            response.raise_for_status()

            soup = BeautifulSoup(response.text, "html.parser")

            books = soup.select("article.product_pod")

            if not books:
                print("No book records found. Stopping scraper.")
                break

            for book in books:

                # Extract book title
                title_tag = book.select_one("h3 a")
                title = title_tag.get("title", "").strip()

                # Extract price
                price_tag = book.select_one(".price_color")
                price_text = price_tag.get_text(strip=True)
                price = float(
                    price_text.replace("£", "").replace("Â", "")
                )

                # Extract rating
                rating_tag = book.select_one(".star-rating")
                rating_classes = rating_tag.get("class", [])

                rating_word = next(
                    (item for item in rating_classes
                     if item in RATING_MAP),
                    "Not Rated"
                )

                rating = RATING_MAP.get(rating_word, 0)

                # Extract availability
                stock_tag = book.select_one(".availability")
                availability = stock_tag.get_text(
                    " ", strip=True
                )

                # Extract product URL
                relative_url = title_tag.get("href")
                product_url = urljoin(
                    response.url, relative_url
                )

                # Store extracted information
                all_books.append({
                    "Book Title": title,
                    "Price (£)": price,
                    "Rating": rating,
                    "Availability": availability,
                    "Product URL": product_url
                })

            print(f"Books collected: {len(books)}")

            # Find next page
            next_link = soup.select_one("li.next a")

            if next_link:
                current_url = urljoin(
                    response.url,
                    next_link.get("href")
                )
                page_number += 1
                time.sleep(1)
            else:
                current_url = None

        except requests.exceptions.RequestException as error:
            print(f"Website request failed: {error}")
            break

    session.close()

    return all_books


# --------------------------------------------------
# 3. SAVE DATA TO CSV
# --------------------------------------------------

def save_to_csv(books):

    if not books:
        print("\nNo data collected. CSV was not created.")
        return

    df = pd.DataFrame(books)

    df.to_csv(
        "books_data.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\n" + "=" * 60)
    print("SCRAPING COMPLETED")
    print("=" * 60)

    print(f"Total books collected: {len(df)}")
    print(f"Total columns: {len(df.columns)}")

    print("\nFirst 5 records:")
    print(df.head().to_string(index=False))

    print("\nCSV file saved successfully: books_data.csv")


# --------------------------------------------------
# 4. MAIN PROGRAM
# --------------------------------------------------

if __name__ == "__main__":

    scraped_books = scrape_books()
    save_to_csv(scraped_books)

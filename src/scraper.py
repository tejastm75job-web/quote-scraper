import requests
from bs4 import BeautifulSoup
import pandas as pd
import os

# Absolute path to /data/quotes.csv
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
output_path = os.path.join(base_dir, "data", "quotes.csv")

# Make sure data folder exists
os.makedirs(os.path.join(base_dir, "data"), exist_ok=True)

base_url = "https://quotes.toscrape.com/page/{}/"
page = 1
quotes_data = []

print("🔍 Starting scraping...")

while True:
    url = base_url.format(page)
    response = requests.get(url)

    if response.status_code != 200:
        break

    soup = BeautifulSoup(response.text, "html.parser")
    quotes = soup.find_all("div", class_="quote")

    if not quotes:
        break

    for quote in quotes:
        text = quote.find("span", class_="text").get_text(strip=True)
        author = quote.find("small", class_="author").get_text(strip=True)
        tags = [tag.get_text(strip=True) for tag in quote.find_all("a", class_="tag")]
        
        quotes_data.append({
            "Quote": text,
            "Author": author,
            "Tags": ", ".join(tags)
        })

    print(f"✅ Page {page} scraped.")
    page += 1

# Save CSV
df = pd.DataFrame(quotes_data)
df.to_csv(output_path, index=False, encoding="utf-8")

print(f"\n🎯 Scraping completed! Data saved to {output_path}")

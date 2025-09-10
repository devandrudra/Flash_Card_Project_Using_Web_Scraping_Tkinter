import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL
url = "https://en.wiktionary.org/wiki/Wiktionary:Frequency_lists/Hindi_1900"

# Add headers to mimic a real browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/138.0.0.0 Safari/537.36"
}

# Fetch the page
response = requests.get(url, headers=headers)
response.raise_for_status()  # Will work now

soup = BeautifulSoup(response.text, 'html.parser')

# Find the table
table = soup.find('table')
if not table:
    raise ValueError("Could not find the frequency table.")

data = []
# Loop over rows (skip the header row)
for tr in table.find_all('tr')[1:]:
    cols = tr.find_all(['td', 'th'])
    if len(cols) >= 3:
        hindi_word = cols[1].get_text(strip=True)
        transliteration = cols[2].get_text(strip=True) if len(cols) > 2 else ''
        data.append({"Hindi": hindi_word, "Transliteration": transliteration})

# Save as CSV
df = pd.DataFrame(data)
df.to_csv('hindi_frequency_list.csv', index=False, encoding='utf-8-sig')

print("✅ Saved successfully! Rows:", len(df))

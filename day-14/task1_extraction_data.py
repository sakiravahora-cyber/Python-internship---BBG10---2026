import requests
from bs4 import BeautifulSoup

# --- Task 1: Extract and print all link destinations ---
html_menu = """
<ul class="nav-links">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a></li>
    <li><a href="/contact">Contact</a></li>
</ul>
"""

soup1 = BeautifulSoup(html_menu, "html.parser")
links = soup1.find_all("a")

print("--- Task 1 ---")
for link in links:
    print(link["href"])


# --- Task 2: Live GET request to example.com ---
print("\n--- Task 2 ---")
url = "https://example.com"
response = requests.get(url)
soup2 = BeautifulSoup(response.text, "html.parser")

# Main title text (<h1>)
title_text = soup2.find("h1").text
print("Main Title:", title_text)

# Destination URL of the link on that page
page_link = soup2.find("a")["href"]
print("Link Destination:", page_link)
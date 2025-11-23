import requests
from bs4 import BeautifulSoup

def get_info(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")

    price_tag = soup.find("span", {"itemprop": "price"})
    price = price_tag.get_text(strip=True) if price_tag else None

    title_tag = soup.find("h1")
    title = title_tag.get_text(strip=True) if title_tag else None

    info = {}
    for item in soup.find_all("div", class_="chars-item"):
        key = item.find("div", class_="chars-name").text.strip()
        val = item.find("div", class_="chars-value").text.strip()
        info[key] = val

    return {
        "title": title,
        "price": price,
        "rooms": info.get("Rooms"),
        "area": info.get("Area"),
        "floor": info.get("Floor"),
        "address": info.get("Address")
    }

url ="https://somon.tj/adv/14633821_2-komn-kvartira-7-etazh-66-m2-shokhmansur-ovir"
data = get_info(url)
print(data)
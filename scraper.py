import requests
from bs4 import BeautifulSoup

def fetch_page(url, tag, cls):
    try:
        r = requests.get(url, timeout=10)
        soup = BeautifulSoup(r.text, "html.parser")
        items = soup.find_all(tag, class_=cls)
        return items[:5]
    except:
        return []

def extract(items):
    out = []
    for i in items:
        title = i.get_text(strip=True)
        link = i.find("a")["href"] if i.find("a") else ""
        out.append(f"{title}\n{link}")
    return "\n\n".join(out)

def get_daily_ca():
    sections = {}

    sections["Polity"] = extract(fetch_page(
        "https://prsindia.org/",
        "div", "views-field-title"
    ))

    sections["Economy"] = extract(fetch_page(
        "https://prsindia.org/budget",
        "div", "views-field-title"
    ))

    sections["Environment"] = extract(fetch_page(
        "https://www.downtoearth.org.in/latest",
        "h3", "m-0 p-0"
    ))

    sections["International Relations"] = extract(fetch_page(
        "https://www.orfonline.org/research/",
        "h3", "card-title"
    ))

    sections["Geography"] = extract(fetch_page(
        "https://www.downtoearth.org.in/climate",
        "h3", "m-0 p-0"
    ))

    sections["Science & Tech"] = extract(fetch_page(
        "https://dst.gov.in/news",
        "h2", "title"
    ))

    return sections

#icerik.py diye yükliyicez tarih, title içerik şeklinde olucak
import requests
from bs4 import BeautifulSoup
from lxml import html

tarih = []

for i in range(2):
    y = 2024
    for a in range(1, 13):
        for g in range(1, 31):
            formatted_date = f"{y}-{str(a).zfill(2)}-{str(g).zfill(2)}"
            tarih.append(f"https://www.milligazete.com.tr/arsiv/{formatted_date}")

url = f"https://www.milligazete.com.tr/arsiv/2025-04-04"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

title = soup.find("title")
print(title.text)

conteiner = soup.find("ul", class_="list underline")

li_elements = conteiner.find_all("li")

for li in li_elements:
    a_tag = li.find("a")

    if a_tag:
        print(a_tag.text.strip())
    else:
        print("Bu <li> etiketinde <a> etiketi bulunmamaktadır.")
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import chromedriver_autoinstaller

from Denemee import container, li_elements

link_listesi = [
    "https://eksisozluk.com/medical-park--1695706?nr=true&rf=medikal%20park",
]

chromedriver_autoinstaller.install() #Chrome driver ile

driver = webdriver.Chrome()

for i in range(len(link_listesi)):
    driver.get(link_listesi[i])
    driver.maximize_window()
    wait = WebDriverWait(driver, 60)

    try:
        sayfa_sayisi = driver.find_element(By.CLASS_NAME, "pager")
        sayi = sayfa_sayisi.find_elements(By.TAG_NAME, "a")

        for a in sayi:
            text = a.text.strip()
            if text.isdigit():
                sayi_int = int(text)

    except:
        sayi_int = 1

    for j in range(1, sayi_int + 1):
        if j != 1:
            driver.get(link_listesi[i] + f"&p={j}") #İlk linki getiriyor

        wait.until(EC.presence_of_element_located((By.ID, "entry-item-list")))
        container = driver.find_element(By.ID, "entry-item-list")
        li_elements = container.find_elements(By.TAG_NAME, "li")

        for li in li_elements:
            try:
                content = li.find_element(By.CLASS_NAME, "content")
                with open("veriler.txt", "a", encoding="utf-8") as f:
                    f.write(content.text + "\n" + "é") # Her yazının orda 'é' işareti var split() komutu ile ayrılabilmesi için
            except:
                continue

driver.quit()

# Kod bütün yorumu çekiyor 'daha fazla' yazısıda dahil


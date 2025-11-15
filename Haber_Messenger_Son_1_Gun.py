#KOD İÇERİĞİNDE YER ALAN ***** KISIMLARI DEĞİŞTİRMELİ VE KENDİ BİLGİLERİNİZİ GİRMELİSİNİZ
def relative_to_datetime(text):
    from datetime import datetime, timedelta
    now = datetime.now()
    if "gün önce" in text:
        sayi = int(text.split()[0])
        return now - timedelta(days=sayi)
    elif "saat önce" in text:
        sayi = int(text.split()[0])
        return now - timedelta(hours=sayi)
    elif "dakika önce" in text:
        sayi = int(text.split()[0])
        return now - timedelta(minutes=sayi)
    else:
        return None

def haberleri_cek():
    import requests
    from bs4 import BeautifulSoup
    from datetime import datetime, timedelta

    url = "https://m5dergi.com/"
    headers = {
        "User-Agent": "*******",
        "Accept-Language": "en-US,en;q=0.5",
        "Referer": "https://www.google.com/",
        "Connection": "keep-alive"
    }

    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")
    haberler = soup.find_all("div", class_="grid-item")

    icerikler = []

    for haber in haberler:
        title_tag = haber.find("h2", class_="thumb-title")
        title = title_tag.text.strip() if title_tag else None

        link_tag = haber.find("a", class_="all-over-thumb-link")
        link = link_tag["href"] if link_tag else None

        desc_tag = haber.find("div", class_="thumb-desc")
        description = desc_tag.text.strip() if desc_tag else "Açıklama yok"

        # Zaman bilgisini çek
        time_tag = haber.find("span", class_="date meta-item fa-before")
        yayin_zamani = None
        if time_tag:
            yayin_zamani = relative_to_datetime(time_tag.get_text(strip=True))

        # Filtre: sadece son 1 gün içindeki haberler
        if title and link and yayin_zamani:
            if datetime.now() - yayin_zamani <= timedelta(days=1):
                icerik = (
                    f"Başlık: {title}\n"
                    f"Link: {link}\n"
                    f"Açıklama: {description}\n"
                    f"Yayın Zamanı: {time_tag.get_text(strip=True)}\n"
                    f"{'-' * 60}"
                )
                icerikler.append(icerik)

    return icerikler


import requests

def telegrama_gonder(icerik):
    TOKEN = "********"
    CHAT_ID = "********"

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": str(icerik)
    }

    response = requests.post(url, json=payload)
    print("Durum:", response.status_code)
    print("Cevap:", response.text)


import time
gonderilenler = set()

while True:
    haberler = haberleri_cek()
    for h in haberler:
        if h not in gonderilenler:
            telegrama_gonder(h)
            gonderilenler.add(h)
            time.sleep(10)  # haberler arası bekleme
    time.sleep(300)  # yeni haberleri kontrol etme aralığı
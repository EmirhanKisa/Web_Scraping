import string

# Kötü kelimeleri oku
with open(r"C:\Users\pc\PycharmProjects\denemeler\kotu_kelimeler.txt", "r", encoding="utf-8") as dosya:
    kotu_kelimeler = set(k.strip().lower() for k in dosya.readlines())

# Verileri oku
with open(r"C:\Users\pc\PycharmProjects\denemeler\veriler.txt", "r", encoding="utf-8") as dosya:
    veriler = dosya.read()

# Yorumları ayır (kontrol amaçlı)
veri = veriler.split("é") if "é" in veriler else veriler.splitlines()

liste = []

for i in veri:
    # Noktalama işaretlerini kaldır ve kelimelere ayır
    kelimeler = [kelime.strip(string.punctuation).lower() for kelime in i.split()]

    # Kötü kelime var mı kontrol et
    if any(kelime in kotu_kelimeler for kelime in kelimeler):
        temiz_yorum = i.replace("\n", " ").strip()
        liste.append(temiz_yorum)

# Yazdır
for s in liste:
    print(s)
    print("\n\n")





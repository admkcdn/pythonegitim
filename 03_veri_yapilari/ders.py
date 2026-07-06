# ============================================================
# DERS 3: VERİ YAPILARI
# ============================================================
# Veri yapıları: Birden fazla veriyi bir arada tutmamızı sağlar.
# Python'da 4 temel veri yapısı: liste, demet, sözlük, küme
# ============================================================

print("=" * 50)
print("1. LİSTE (list) - Sıralı, değiştirilebilir")
print("=" * 50)

# Köşeli parantez [] ile oluşturulur
meyveler = ["elma", "armut", "muz"]
print("Meyveler:", meyveler)

# Elemanlara indeks ile erişim (0'dan başlar)
print("İlk meyve:", meyveler[0])
print("Son meyve:", meyveler[-1])  # -1 son eleman

# Eleman ekleme ve değiştirme
meyveler.append("çilek")  # Sona ekler
print("Çilek eklendi:", meyveler)

meyveler[1] = "kiraz"  # 2. elemanı değiştirir
print("Armut -> kiraz:", meyveler)

# Liste uzunluğu
print("Liste uzunluğu:", len(meyveler))

# Dilimleme (slicing): [başlangıç:bitiş]
sayilar = [10, 20, 30, 40, 50]
print("İlk 3 eleman:", sayilar[0:3])
print("Ortadaki elemanlar:", sayilar[1:4])


print("\n" + "=" * 50)
print("2. DEMET (tuple) - Sıralı, değiştirilemez")
print("=" * 50)

# Normal parantez () ile oluşturulur
koordinat = (41.0, 29.0)
print("Koordinat:", koordinat)
print("Enlem:", koordinat[0])

# Demet elemanları değiştirilemez!
# koordinat[0] = 42  # HATA verir!

# Tek elemanlı demet: virgül gerekir
tek = (5,)


print("\n" + "=" * 50)
print("3. SÖZLÜK (dict) - Anahtar-değer çiftleri")
print("=" * 50)

# Süslü parantez {} ile oluşturulur
ogrenci = {
    "ad": "Ali",
    "soyad": "Demir",
    "yas": 19,
    "bolum": "Bilgisayar"
}
print("Öğrenci:", ogrenci)

# Anahtar ile değere erişim
print("Ad:", ogrenci["ad"])
print("Bölüm:", ogrenci["bolum"])

# Yeni anahtar ekleme veya güncelleme
ogrenci["not"] = 88
print("Not eklendi:", ogrenci)

# Tüm anahtarları veya değerleri alma
print("Anahtarlar:", list(ogrenci.keys()))
print("Değerler:", list(ogrenci.values()))


print("\n" + "=" * 50)
print("4. KÜME (set) - Sırasız, tekrarsız elemanlar")
print("=" * 50)

# Süslü parantez {} veya set() ile oluşturulur
renkler = {"kırmızı", "mavi", "yeşil", "mavi"}  # mavi tekrar etmez
print("Renkler:", renkler)

renkler.add("sarı")
print("Sarı eklendi:", renkler)

# Kümelerde indeks yoktur, sıra garanti değildir


print("\n" + "=" * 50)
print("5. LİSTE İÇİNDE GEZİNME")
print("=" * 50)

sehirler = ["Ankara", "İstanbul", "İzmir"]

for sehir in sehirler:
    print("-", sehir)

# enumerate: hem indeks hem değer
for index, sehir in enumerate(sehirler):
    print(f"{index}. şehir: {sehir}")


print("\n" + "=" * 50)
print("6. YAYGIN LİSTE METODLARI")
print("=" * 50)

notlar = [70, 85, 60, 90, 75]

print("Notlar:", notlar)
print("Minimum:", min(notlar))
print("Maximum:", max(notlar))
print("Toplam:", sum(notlar))
print("Ortalama:", sum(notlar) / len(notlar))

notlar.sort()  # Küçükten büyüğe sıralar
print("Sıralı:", notlar)

notlar.reverse()  # Ters çevirir
print("Ters:", notlar)


print("\n" + "=" * 50)
print("7. İÇ İÇE VERİ YAPILARI")
print("=" * 50)

# Liste içinde sözlük
ogrenciler = [
    {"ad": "Ayşe", "not": 90},
    {"ad": "Mehmet", "not": 75},
    {"ad": "Zeynep", "not": 82}
]

for ogr in ogrenciler:
    print(f"{ogr['ad']}: {ogr['not']} puan")


print("\n--- Ders 3 tamamlandı. Şimdi odev.py dosyasına geçin! ---")

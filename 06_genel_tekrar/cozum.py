# ============================================================
# ÖDEV 6 - ÇÖZÜMLER
# ============================================================

print("=" * 50)
print("ÖDEV 6 - ÇÖZÜMLER")
print("=" * 50)

# SORU 1
urunler = [
    {"ad": "Kalem", "fiyat": 15},
    {"ad": "Defter", "fiyat": 45},
    {"ad": "Silgi", "fiyat": 8}
]

toplam = 0
for urun in urunler:
    print(f"{urun['ad']}: {urun['fiyat']} TL")
    toplam += urun["fiyat"]

print(f"\nToplam: {toplam} TL")

if toplam > 100:
    indirim = toplam * 0.10
    odenecek = toplam - indirim
    print(f"İndirim (%10): {indirim:.2f} TL")
    print(f"Ödenecek: {odenecek:.2f} TL")
else:
    print("İndirim uygulanmadı (100 TL altı).")

# SORU 2
uc_bolunen = 0
bes_bolunen = 0
print("\n15'in katları:")

for i in range(1, 101):
    if i % 3 == 0:
        uc_bolunen += 1
    if i % 5 == 0:
        bes_bolunen += 1
    if i % 3 == 0 and i % 5 == 0:
        print(i, end=" ")

print(f"\n\n3'e bölünen sayı adedi: {uc_bolunen}")
print(f"5'e bölünen sayı adedi: {bes_bolunen}")

# SORU 3
notlar = {"Ali": 55, "Ayşe": 88, "Can": 42, "Deniz": 76, "Ece": 91}

gecenler = []
kalanlar = []

for isim, not_puani in notlar.items():
    if not_puani >= 50:
        gecenler.append(isim)
    else:
        kalanlar.append(isim)

print(f"\nGeçenler: {gecenler}")
print(f"Kalanlar: {kalanlar}")
print(f"Sınıf ortalaması: {sum(notlar.values()) / len(notlar):.1f}")

# SORU 4
# sayi = int(input("Pozitif bir sayı girin: "))
# asal = True
#
# if sayi < 2:
#     asal = False
# else:
#     for i in range(2, sayi):
#         if sayi % i == 0:
#             asal = False
#             break
#
# if asal:
#     print(f"{sayi} asal bir sayıdır.")
# else:
#     print(f"{sayi} asal bir sayı değildir.")

print("\n(Soru 4 input gerektirdiği için yorum satırında bırakıldı.)")

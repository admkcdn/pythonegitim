# ============================================================
# ÖDEV 4 - ÇÖZÜMLER
# ============================================================

print("=" * 50)
print("ÖDEV 4 - ÇÖZÜMLER")
print("=" * 50)

# SORU 1
sayi = 7

if sayi > 0:
    print("Sayı pozitif")
elif sayi < 0:
    print("Sayı negatif")
else:
    print("Sayı sıfır")

# SORU 2
not_puani = 45

if not_puani >= 50:
    print("\nGeçti")
else:
    print("\nKaldı")

# SORU 3
yas = 22
ogrenci = True

if 18 <= yas <= 25 and ogrenci:
    print("\nİndirim uygulanır")
else:
    print("\nİndirim uygulanmaz")

# SORU 4
gelir = 15000
gider = 12000

if gelir > gider:
    print(f"\nTasarruf: {gelir - gider} TL")
elif gelir < gider:
    print(f"\nAçık: {gider - gelir} TL")
else:
    print("\nDengede")

# SORU 5
puan = 83

if puan >= 90:
    harf = "A"
elif puan >= 80:
    harf = "B"
elif puan >= 70:
    harf = "C"
elif puan >= 60:
    harf = "D"
else:
    harf = "F"

print(f"\nPuan: {puan} -> Harf notu: {harf}")

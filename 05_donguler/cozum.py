# ============================================================
# ÖDEV 5 - ÇÖZÜMLER
# ============================================================

print("=" * 50)
print("ÖDEV 5 - ÇÖZÜMLER")
print("=" * 50)

# SORU 1
print("1'den 20'ye:")
for i in range(1, 21):
    print(i, end=" ")
print("\n")

# SORU 2
print("1'den 50'ye çift sayılar:")
for i in range(2, 51, 2):
    print(i, end=" ")
print("\n")

# SORU 3
notlar = [45, 78, 92, 55, 88, 34, 67]
gecen_sayisi = 0
for not_puani in notlar:
    if not_puani >= 50:
        gecen_sayisi += 1
print(f"Geçen öğrenci sayısı: {gecen_sayisi}")

# SORU 4
toplam = 0
for i in range(1, 11):
    toplam += i
print(f"1'den 10'a toplam: {toplam}")

# SORU 5
sayi = 100
while sayi >= 10:
    print(sayi)
    sayi -= 10

# SORU 6 (BONUS)
print("\n5'in çarpım tablosu:")
for i in range(1, 11):
    print(f"5 x {i} = {5 * i}")

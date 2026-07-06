# ============================================================
# ÖDEV 2 - ÇÖZÜMLER
# ============================================================

print("=" * 50)
print("ÖDEV 2 - ÇÖZÜMLER")
print("=" * 50)

# SORU 1
puan = 0
print("Başlangıç:", puan)

puan += 20
print("+= 20:", puan)

puan += 15
print("+= 15:", puan)

puan -= 5
print("-= 5:", puan)

puan *= 2
print("*= 2:", puan)

# SORU 2
a = 100
b = 30
print(f"\nToplam: {a + b}")
print(f"Fark: {a - b}")
print(f"Çarpım: {a * b}")
print(f"Tam bölüm: {a // b}")
print(f"Kalan: {a % b}")

# SORU 3
x = 5
y = 12
print(f"\nÖnce: x = {x}, y = {y}")
x, y = y, x
print(f"Sonra: x = {x}, y = {y}")

# SORU 4
dogru = 8
yanlis = 2
bos = 0
toplam_puan = dogru * 4 + yanlis * (-1)
print(f"\nToplam puan: {toplam_puan}")

# SORU 5
not_ortalamasi = 72
print(f"\na) {not_ortalamasi >= 50}")
print(f"b) {not_ortalamasi >= 85}")
print(f"c) {not_ortalamasi >= 50 and not_ortalamasi < 70}")
print(f"d) {not_ortalamasi < 50 or not_ortalamasi >= 90}")

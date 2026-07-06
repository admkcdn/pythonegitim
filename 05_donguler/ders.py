# ============================================================
# DERS 5: DÖNGÜLER (FOR ve WHILE)
# ============================================================
# Döngü: Aynı işlemi birden fazla kez tekrarlamamızı sağlar.
# ============================================================

print("=" * 50)
print("1. FOR DÖNGÜSÜ - LİSTE ÜZERİNDE")
print("=" * 50)

# for degisken in liste:
#     yapilacak_islem

renkler = ["kırmızı", "mavi", "yeşil"]

for renk in renkler:
    print("Renk:", renk)


print("\n" + "=" * 50)
print("2. FOR DÖNGÜSÜ - RANGE İLE")
print("=" * 50)

# range(bitis)           -> 0'dan bitiş-1'e kadar
# range(baslangic, bitis) -> baslangictan bitiş-1'e kadar
# range(baslangic, bitis, adim) -> adım adım

print("0'dan 4'e:")
for i in range(5):
    print(i, end=" ")
print()

print("\n2'den 7'ye:")
for i in range(2, 8):
    print(i, end=" ")
print()

print("\n0'dan 10'a 2'şer:")
for i in range(0, 11, 2):
    print(i, end=" ")
print()


print("\n" + "=" * 50)
print("3. WHILE DÖNGÜSÜ")
print("=" * 50)

# Koşul True olduğu sürece tekrarlar
# DİKKAT: Sonsuz döngüye girmemek için koşulu güncelleyin!

sayac = 1

while sayac <= 5:
    print(f"Sayac: {sayac}")
    sayac += 1  # sayac = sayac + 1

print("While döngüsü bitti.")


print("\n" + "=" * 50)
print("4. BREAK ve CONTINUE")
print("=" * 50)

# break: Döngüyü tamamen durdurur
print("Break örneği (3'te dur):")
for i in range(1, 10):
    if i == 3:
        break
    print(i, end=" ")
print()

# continue: O turu atlar, döngü devam eder
print("\nContinue örneği (5'i atla):")
for i in range(1, 8):
    if i == 5:
        continue
    print(i, end=" ")
print()


print("\n" + "=" * 50)
print("5. FOR + IF BİRLİKTE")
print("=" * 50)

sayilar = [3, 7, 12, 5, 18, 9]

print("Çift sayılar:")
for sayi in sayilar:
    if sayi % 2 == 0:
        print(sayi, end=" ")
print()


print("\n" + "=" * 50)
print("6. TOPLAM VE SAYAÇ ÖRNEKLERİ")
print("=" * 50)

# 1'den 10'a kadar toplam
toplam = 0
for i in range(1, 11):
    toplam += i
print("1'den 10'a toplam:", toplam)

# 50'den büyük kaç sayı var?
sayilar = [23, 67, 12, 89, 45, 91, 3]
buyuk_sayisi = 0
for s in sayilar:
    if s > 50:
        buyuk_sayisi += 1
print("50'den büyük sayı adedi:", buyuk_sayisi)


print("\n" + "=" * 50)
print("7. İÇ İÇE DÖNGÜLER")
print("=" * 50)

# Çarpım tablosu (2'den 4'e kadar)
print("Mini çarpım tablosu:")
for i in range(2, 5):
    for j in range(1, 4):
        print(f"{i} x {j} = {i * j}")
    print("---")


print("\n" + "=" * 50)
print("8. WHILE İLE KULLANICI GİRİŞİ (ÖRNEK)")
print("=" * 50)

# Tahmin oyunu mantığı (yorum satırında):
# gizli = 7
# tahmin = 0
# while tahmin != gizli:
#     tahmin = int(input("1-10 arası tahmin: "))
#     if tahmin < gizli:
#         print("Daha büyük sayı dene")
#     elif tahmin > gizli:
#         print("Daha küçük sayı dene")
# print("Tebrikler, bildiniz!")

print("Tahmin oyunu örneği yukarıdaki yorum satırlarındadır.")


print("\n" + "=" * 50)
print("9. PRATİK: FAKTÖRİYEL HESAPLAMA")
print("=" * 50)

# 5! = 5 x 4 x 3 x 2 x 1 = 120
n = 5
faktoriyel = 1

for i in range(1, n + 1):
    faktoriyel *= i

print(f"{n}! = {faktoriyel}")


print("\n--- Ders 5 tamamlandı. Şimdi odev.py dosyasına geçin! ---")

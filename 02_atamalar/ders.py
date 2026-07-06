# ============================================================
# DERS 2: ATAMA İŞLEMLERİ
# ============================================================
# Atama: Bir değişkene değer vermek veya güncellemek.
# Python'da = işareti "eşittir" değil, "atama" anlamına gelir.
# ============================================================

print("=" * 50)
print("1. TEMEL ATAMA (=)")
print("=" * 50)

x = 10
print("x =", x)

x = 20  # Eski değer silinir, yeni değer yazılır
print("x yeniden atandı:", x)


print("\n" + "=" * 50)
print("2. KISA ATAMA OPERATÖRLERİ")
print("=" * 50)

# x = x + 5  yerine  x += 5  yazılabilir

sayi = 10
print("Başlangıç:", sayi)

sayi += 5   # sayi = sayi + 5
print("+= 5 sonrası:", sayi)

sayi -= 3   # sayi = sayi - 3
print("-= 3 sonrası:", sayi)

sayi *= 2   # sayi = sayi * 2
print("*= 2 sonrası:", sayi)

sayi /= 4   # sayi = sayi / 4  (sonuç float olur)
print("/= 4 sonrası:", sayi)


print("\n" + "=" * 50)
print("3. DİĞER KISA ATAMALAR")
print("=" * 50)

a = 17

a //= 5   # Tam bölme: 17 // 5 = 3
print("17 //= 5  ->", a)

a = 17
a %= 5    # Kalan (mod): 17 % 5 = 2
print("17 %= 5   ->", a)

a = 2
a **= 3   # Üs alma: 2 ** 3 = 8
print("2 **= 3   ->", a)


print("\n" + "=" * 50)
print("4. ÇOKLU ATAMA")
print("=" * 50)

# Aynı anda birden fazla değişkene değer atama
m, n, p = 1, 2, 3
print("m =", m, ", n =", n, ", p =", p)

# İki değişkenin değerini yer değiştirme (swap)
a = 5
b = 10
print("Önce: a =", a, ", b =", b)

a, b = b, a  # Python'da kolay yer değiştirme
print("Sonra: a =", a, ", b =", b)


print("\n" + "=" * 50)
print("5. ARİTMETİK OPERATÖRLER")
print("=" * 50)

x = 10
y = 3

print("x + y =", x + y)    # Toplama: 13
print("x - y =", x - y)    # Çıkarma: 7
print("x * y =", x * y)    # Çarpma: 30
print("x / y =", x / y)    # Bölme: 3.333...
print("x // y =", x // y)  # Tam bölme: 3
print("x % y =", x % y)    # Kalan: 1
print("x ** y =", x ** y)  # Üs: 1000


print("\n" + "=" * 50)
print("6. KARŞILAŞTIRMA OPERATÖRLERİ")
print("=" * 50)
# Sonuç her zaman True veya False döner

print("5 == 5 :", 5 == 5)    # Eşit mi?
print("5 != 3 :", 5 != 3)    # Eşit değil mi?
print("5 > 3  :", 5 > 3)     # Büyük mü?
print("5 < 3  :", 5 < 3)     # Küçük mü?
print("5 >= 5 :", 5 >= 5)    # Büyük veya eşit mi?
print("5 <= 3 :", 5 <= 3)    # Küçük veya eşit mi?


print("\n" + "=" * 50)
print("7. MANTIK OPERATÖRLERİ")
print("=" * 50)

yas = 20
puan = 85

# and: Her iki koşul da doğru olmalı
print("18 <= yas <= 25 and puan >= 70:", 18 <= yas <= 25 and puan >= 70)

# or: En az biri doğru olmalı
print("yas < 18 or puan >= 90:", yas < 18 or puan >= 90)

# not: Tersini alır
print("not (yas < 18):", not (yas < 18))


print("\n--- Ders 2 tamamlandı. Şimdi odev.py dosyasına geçin! ---")

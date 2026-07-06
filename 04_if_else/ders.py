# ============================================================
# DERS 4: IF / ELIF / ELSE (KOŞULLU İFADELER)
# ============================================================
# Programın belirli koşullara göre farklı işlem yapmasını sağlar.
# Girintileme (indentation) Python'da çok önemlidir!
# ============================================================

print("=" * 50)
print("1. TEMEL IF YAPISI")
print("=" * 50)

yas = 20

if yas >= 18:
    print("Reşitsiniz, oy kullanabilirsiniz.")

# Koşul False ise hiçbir şey yazdırılmaz


print("\n" + "=" * 50)
print("2. IF - ELSE YAPISI")
print("=" * 50)

sicaklik = 15

if sicaklik >= 25:
    print("Hava çok sıcak!")
else:
    print("Hava serin veya soğuk.")


print("\n" + "=" * 50)
print("3. IF - ELIF - ELSE YAPISI")
print("=" * 50)

# Birden fazla koşul kontrol edilebilir
# elif = "else if" (aksi halde eğer)

not_puani = 75

if not_puani >= 90:
    print("Not: AA")
elif not_puani >= 80:
    print("Not: BA")
elif not_puani >= 70:
    print("Not: BB")
elif not_puani >= 60:
    print("Not: CB")
elif not_puani >= 50:
    print("Not: CC")
else:
    print("Not: FF - Kaldınız")


print("\n" + "=" * 50)
print("4. İÇ İÇE IF (NESTED IF)")
print("=" * 50)

yas = 25
ehliyet = True

if yas >= 18:
    if ehliyet:
        print("Araba kullanabilirsiniz.")
    else:
        print("Yaşınız uygun ama ehliyetiniz yok.")
else:
    print("Yaşınız yeterli değil.")


print("\n" + "=" * 50)
print("5. MANTIK OPERATÖRLERİ İLE KOŞUL")
print("=" * 50)

kullanici = "admin"
sifre = "1234"

if kullanici == "admin" and sifre == "1234":
    print("Giriş başarılı!")
else:
    print("Kullanıcı adı veya şifre hatalı.")

# or örneği
gun = "cumartesi"

if gun == "cumartesi" or gun == "pazar":
    print("Hafta sonu, dinlenme günü!")
else:
    print("Hafta içi, çalışma günü.")


print("\n" + "=" * 50)
print("6. IN OPERATÖRÜ")
print("=" * 50)

# Bir değerin listede/demette olup olmadığını kontrol eder
meyveler = ["elma", "armut", "muz"]
aranan = "elma"

if aranan in meyveler:
    print(f"{aranan} listede var.")
else:
    print(f"{aranan} listede yok.")


print("\n" + "=" * 50)
print("7. TEK SATIRLI IF (TERNARY)")
print("=" * 50)

# Kısa yazım: deger_if_true if kosul else deger_if_false
yas = 16
durum = "Reşit" if yas >= 18 else "Reşit değil"
print(durum)


print("\n" + "=" * 50)
print("8. PRATİK ÖRNEK: BASİT HESAP MAKİNESİ")
print("=" * 50)

sayi1 = 10
sayi2 = 3
islem = "+"

if islem == "+":
    sonuc = sayi1 + sayi2
elif islem == "-":
    sonuc = sayi1 - sayi2
elif islem == "*":
    sonuc = sayi1 * sayi2
elif islem == "/":
    if sayi2 != 0:
        sonuc = sayi1 / sayi2
    else:
        sonuc = "Sıfıra bölünemez!"
else:
    sonuc = "Geçersiz işlem"

print(f"{sayi1} {islem} {sayi2} = {sonuc}")


print("\n--- Ders 4 tamamlandı. Şimdi odev.py dosyasına geçin! ---")

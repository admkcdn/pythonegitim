# ============================================================
# DERS 1: DEĞİŞKENLER VE TEMEL VERİ TİPLERİ
# ============================================================
# Değişken: Bir bilgiyi saklamak için kullandığımız isimlendirilmiş kutudur.
# Python'da değişken tanımlarken tip belirtmeye gerek yoktur.
# ============================================================

print("=" * 50)
print("1. DEĞİŞKEN NEDİR?")
print("=" * 50)

# Değişken oluşturma: isim = değer
isim = "Ayşe"
yas = 20
boy = 1.65
ogrenci_mi = True

print("İsim:", isim)
print("Yaş:", yas)
print("Boy:", boy)
print("Öğrenci mi:", ogrenci_mi)


print("\n" + "=" * 50)
print("2. TEMEL VERİ TİPLERİ")
print("=" * 50)

# --- str (metin / string) ---
# Tırnak içinde yazılır: "..." veya '...'
sehir = "Ankara"
mesaj = 'Merhaba dünya!'
print("Metin (str):", sehir, "-", type(sehir))

# --- int (tam sayı) ---
# Negatif veya pozitif tam sayılar
sayi1 = 42
sayi2 = -7
print("Tam sayı (int):", sayi1, "-", type(sayi1))

# --- float (ondalıklı sayı) ---
# Nokta ile yazılır
fiyat = 19.99
sicaklik = -3.5
print("Ondalıklı (float):", fiyat, "-", type(fiyat))

# --- bool (mantıksal: True / False) ---
# Doğru veya yanlış değerler
aktif = True
kapali = False
print("Mantıksal (bool):", aktif, "-", type(aktif))


print("\n" + "=" * 50)
print("3. DEĞİŞKEN İSİMLENDİRME KURALLARI")
print("=" * 50)

# ✓ Doğru isimler:
ad_soyad = "Mehmet Yılmaz"   # alt çizgi kullanılabilir
not_ortalamasi = 85.5        # sayı ile başlayamaz ama içinde olabilir
x = 10                       # kısa isimler de geçerli

# ✗ Yanlış isimler (yorum satırı olarak bırakıldı):
# 2sayi = 5        # sayı ile başlayamaz
# ad-soyad = "Ali" # tire (-) kullanılamaz
# class = "A"      # Python'ın ayrılmış kelimeleri kullanılamaz

print("Doğru isimlendirme örneği:", ad_soyad)


print("\n" + "=" * 50)
print("4. DEĞİŞKEN DEĞERİNİ DEĞİŞTİRME")
print("=" * 50)

puan = 50
print("Başlangıç puanı:", puan)

puan = 75  # Aynı isimle yeni değer atandı
print("Güncellenmiş puan:", puan)


print("\n" + "=" * 50)
print("5. METİNLERLE ÇALIŞMA")
print("=" * 50)

ad = "Zeynep"
selamlama = "Merhaba, " + ad + "!"
print(selamlama)

# f-string: metin içine değişken yerleştirme (en pratik yöntem)
print(f"{ad} {yas} yaşında ve {sehir} şehrinde yaşıyor.")


print("\n" + "=" * 50)
print("6. KULLANICIDAN VERİ ALMA (input)")
print("=" * 50)

# input() her zaman metin (str) döndürür
# Sayıya çevirmek için int() veya float() kullanılır

# Örnek (yorum satırı - otomatik çalışmasın diye):
# kullanici_adi = input("Adınızı girin: ")
# kullanici_yas = int(input("Yaşınızı girin: "))
# print(f"Hoş geldin {kullanici_adi}, {kullanici_yas} yaşındasın!")

print("input() örneği yukarıdaki yorum satırlarında gösterilmiştir.")
print("Denemek için yorum işaretlerini (#) kaldırın.")


print("\n" + "=" * 50)
print("7. TİP DÖNÜŞÜMÜ")
print("=" * 50)

metin_sayi = "100"
gercek_sayi = int(metin_sayi)  # str -> int
print("'100' metni sayıya çevrildi:", gercek_sayi, type(gercek_sayi))

sayi = 42
metin = str(sayi)  # int -> str
print("42 sayısı metne çevrildi:", metin, type(metin))

ondalik = 3.14
tam = int(ondalik)  # float -> int (ondalık kısım atılır)
print("3.14'ün tam kısmı:", tam)

print("\n--- Ders 1 tamamlandı. Şimdi odev.py dosyasına geçin! ---")

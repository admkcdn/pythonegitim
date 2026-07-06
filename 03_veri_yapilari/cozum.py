# ============================================================
# ÖDEV 3 - ÇÖZÜMLER
# ============================================================

print("=" * 50)
print("ÖDEV 3 - ÇÖZÜMLER")
print("=" * 50)

# SORU 1
filmler = ["Inception", "Matrix", "Interstellar", "Avatar", "Titanic"]
print("Filmler:", filmler)
print("3. film:", filmler[2])
filmler.append("Gladiator")
print("Yeni film eklendi:", filmler)

# SORU 2
araba = {
    "marka": "Toyota",
    "model": "Corolla",
    "yil": 2020,
    "km": 45000
}
print(f"\n{araba['marka']} {araba['model']}, {araba['yil']} model, {araba['km']} km")

# SORU 3
notlar = [65, 78, 92, 55, 88]
print(f"\nEn yüksek: {max(notlar)}")
print(f"En düşük: {min(notlar)}")
print(f"Ortalama: {sum(notlar) / len(notlar):.1f}")

# SORU 4
sayilar = [1, 2, 2, 3, 3, 3, 4, 5, 5]
benzersiz = set(sayilar)
print(f"\nTekrar edenler çıkarıldı: {benzersiz}")

# SORU 5
arkadaslar = [
    {"ad": "Ali", "yas": 20},
    {"ad": "Ayşe", "yas": 21},
    {"ad": "Can", "yas": 19}
]

print()
for kisi in arkadaslar:
    print(f"Ad: {kisi['ad']}, Yaş: {kisi['yas']}")

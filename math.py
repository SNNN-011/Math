# Tugas Mandiri 1 - Pemrograman Python

print("=== 1. Perkenalan Diri ===")
x = input("Masukkan Nama: ")
y = input("Masukkan Nama Universitas: ")
z = input("Masukkan NIM: ")

print(f"Perkenalkan Nama saya {x}, saya kuliah di {y} dengan NIM {z}")
print("-" * 30)


print("\n=== 2. Menghitung Luas Segitiga ===")
alas = float(input("Alas Segi Tiga = "))
tinggi = float(input("Tinggi Segi Tiga = "))
luas_segitiga = 0.5 * alas * tinggi
print(f"Luas Segi Tiga = {luas_segitiga}")
print("-" * 30)


print("\n=== 3. Menghitung Keliling, Luas & Volume Balok ===")
p = float(input("Masukkan Panjang Balok: "))
l = float(input("Masukkan Lebar Balok: "))
t = float(input("Masukkan Tinggi Balok: "))

keliling_balok = 4 * (p + l + t)
luas_permukaan_balok = 2 * (p*l + p*t + l*t)
volume_balok = p * l * t

print(f"Keliling Balok: {keliling_balok}")
print(f"Luas Balok: {luas_permukaan_balok}")
print(f"Volume Balok: {volume_balok}")
print("-" * 30)


print("\n=== 4. Menghitung Keliling, Luas & Volume Kubus ===")
sisi = float(input("Masukkan Sisi Kubus: "))

keliling_kubus = 12 * sisi
luas_permukaan_kubus = 6 * (sisi ** 2)
volume_kubus = sisi ** 3

print(f"Keliling Kubus: {keliling_kubus}")
print(f"Luas Kubus: {luas_permukaan_kubus}")
print(f"Volume Kubus: {volume_kubus}")
print("-" * 30)
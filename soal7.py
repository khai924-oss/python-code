print("=== DAFTAR MENU KANTIN ===")
print("1. Es Teh       - Rp5.000")
print("2. Es Jeruk    - Rp7.000")
print("3. Kopi       - Rp8.000")
print("4. Susu      - Rp6.000")
print("==========================")

kode = int(input("Masukkan kode menu yang ingin dipesan: "))

match kode:
    case 1:
        nama_menu = "Es teh"
        harga = "Rp5.000"
    case 2:
        nama_menu = "Es jeruk"
        harga = "Rp7.000"
    case 3:
        nama_menu = "Kopi"
        harga = "Rp8.000"
    case 4:
        nama_menu = "Susu"
        harga = "Rp6.000"
    case _:
        nama_menu = "Menu tidak tersedia"
        harga = ""
        
if nama_menu != "Menu tidak tersedia":
    print(f"\nAnda memesan: {nama_menu}")
    print(f"Harga: {harga}")
else:
    print(f"\n{nama_menu}")
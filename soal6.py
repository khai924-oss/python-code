print("=== DAFTAR BULAN ===")
print("1. Januari")
print("2. Februari")
print("3. Maret")
print("4. April")
print("5. Mei")
print("6. Juni")

kode = int(input("Masukkan kode bulan: "))

match kode:
    case 1:
        nama_bulan = "Januari"
    case 2:
       nama_bulan = "Februari"
    case 3:
        nama_bulan = "Maret"
    case 4:
        nama_bulan = "April"
    case 5:
            nama_bulan = "Mei"
    case 6:
        nama_bulan = "Juni"
    case _:
        nama_menu = "Bulan tidak tersedia"
        
        
if nama_bulan!= "Bulan tidak tersedia":
    print(f"\nAnda memilih: {nama_bulan}")
else:
    print(f"\n{nama_bulan}")
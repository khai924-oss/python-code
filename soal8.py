print("=== KATEGORI UJIAN ===")
print("1. Teori")
print("2. Praktik")
print("==========================")

kode = int(input("Masukkan kode Ujian: "))

match kode:
    case 1:
        kategori_ujian = "Teori"
    case 2:
        kategori_ujian = "Praktik"
        
nilai = int(input("\nmasukkan nilai anda: "))

if nilai >= 75:
    print("anda lulus")
else :
    print("maaf, anda tidak lulus")
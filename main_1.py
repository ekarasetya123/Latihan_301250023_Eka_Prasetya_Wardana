import geometri

def main():
    print("=" * 50)
    print("PROGRAM PERHITUNGAN GEOMETRI")
    print("=" * 50)
    
    # Menggunakan fungsi dari modul geometri
    
    # 1. Menghitung luas persegi
    sisi_persegi = 8
    luas_p = geometri.luas_persegi(sisi_persegi)
    print(f"\n1. Luas Persegi")
    print(f"   Sisi: {sisi_persegi}")
    print(f"   Luas: {luas_p}")
    
    # 2. Menghitung luas lingkaran
    jari = 10
    luas_l = geometri.luas_lingkaran(jari)
    print(f"\n2. Luas Lingkaran")
    print(f"   Jari-jari: {jari}")
    print(f"   Luas: {luas_l:.2f}")
    
    # 3. Menghitung luas segitiga
    alas = 12
    tinggi = 9
    luas_s = geometri.luas_segitiga(alas, tinggi)
    print(f"\n3. Luas Segitiga")
    print(f"   Alas: {alas}")
    print(f"   Tinggi: {tinggi}")
    print(f"   Luas: {luas_s}")
    
    print("\n" + "=" * 50)
    
    # Input dari user (opsional)
    print("\nIngin menghitung sendiri? (y/n): ", end="")
    pilihan = input().lower()
    
    if pilihan == 'y':
        print("\nPilih bangun datar:")
        print("1. Persegi")
        print("2. Lingkaran")
        print("3. Segitiga")
        
        pilih = input("Pilihan (1-3): ")
        
        if pilih == '1':
            s = float(input("Masukkan panjang sisi: "))
            print(f"Luas persegi: {geometri.luas_persegi(s)}")
        elif pilih == '2':
            r = float(input("Masukkan jari-jari: "))
            print(f"Luas lingkaran: {geometri.luas_lingkaran(r):.2f}")
        elif pilih == '3':
            a = float(input("Masukkan alas: "))
            t = float(input("Masukkan tinggi: "))
            print(f"Luas segitiga: {geometri.luas_segitiga(a, t)}")
        else:
            print("Pilihan tidak valid!")


if __name__ == "__main__":
    main()
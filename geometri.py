import math

def luas_persegi(sisi):
    """
    Menghitung luas persegi
    
    Parameter:
    sisi (float): panjang sisi persegi
    
    Return:
    float: luas persegi
    """
    return sisi * sisi


def luas_lingkaran(jari_jari):
    """
    Menghitung luas lingkaran
    
    Parameter:
    jari_jari (float): jari-jari lingkaran
    
    Return:
    float: luas lingkaran
    """
    return math.pi * jari_jari ** 2


def luas_segitiga(alas, tinggi):
    """
    Menghitung luas segitiga
    
    Parameter:
    alas (float): panjang alas segitiga
    tinggi (float): tinggi segitiga
    
    Return:
    float: luas segitiga
    """
    return 0.5 * alas * tinggi


# Testing modul (opsional)
if __name__ == "__main__":
    print("Testing modul geometri:")
    print(f"Luas persegi (sisi 5): {luas_persegi(5)}")
    print(f"Luas lingkaran (jari-jari 7): {luas_lingkaran(7):.2f}")
    print(f"Luas segitiga (alas 6, tinggi 8): {luas_segitiga(6, 8)}")
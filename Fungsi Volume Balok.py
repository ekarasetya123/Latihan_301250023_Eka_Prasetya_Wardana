def volume_balok(panjang, lebar, tinggi):
    """
    Menghitung volume balok
    
    Parameter:
    panjang (float): panjang balok
    lebar (float): lebar balok
    tinggi (float): tinggi balok
    
    Return:
    float: volume balok
    """
    return panjang * lebar * tinggi


# Contoh penggunaan
if __name__ == "__main__":
    p = 7
    l = 3
    t = 4
    
    hasil = volume_balok(p, l, t)
    print(f"Volume balok dengan panjang {p}, lebar {l}, dan tinggi {t} adalah: {hasil}")
    
    # Contoh lain
    print(f"Volume balok (10, 5, 2): {volume_balok(10, 5, 2)}")
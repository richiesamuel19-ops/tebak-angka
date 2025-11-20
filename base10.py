#tebak angka menggunakan
#1. while true
#2. conditional
#3.break dan continue

import os,time,random

while True:
    print("\nTebak Angka!")
    print("-- Rule --")
    print("Kekurangan! ketika angka terlalu sedikit dari target")
    print("Kelebihan! ketika angka terlalu banyak dari target")
    print("-- Menu --")
    print("1. Main")
    print("2. Keluar")
    
    cois = int(input("= "))
    
    if cois == 1:
        print("Let's play!")
        tebak = random.randint(1, 10)
        kesempatan = 5  # jumlah percobaan
        
        while kesempatan > 0:
            print(f"\nKesempatan tersisa: {kesempatan}")
            masuk = int(input("Tebak angkanya (1-10): "))
            
            if masuk == tebak:
                print("🎉 Yey ketebak!")
                print("Angkanya adalah =", tebak)
                break
            elif masuk < tebak:
                print("Terlalu kecil, tambahin lagi!")
            else:
                print("Terlalu besar, kurangi lagi!")
            
            kesempatan -= 1  # kurangi setiap percobaan
        
        if kesempatan == 0:
            print("\n😢 Kesempatan habis!")
            print("Angka yang benar adalah =", tebak)
            
    elif cois == 2:
        print("Papay 👋")
        break
    else:
        print("Salah input! Coba lagi.")
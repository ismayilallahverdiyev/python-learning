tapshiriqlar = []

while True:
    print("1. Əlavə et")
    print("2. Siyahıya bax")
    print("3. Tapşırıq sil")
    print("4. Çıxış")
    secim = input("Seçim: ")

    if secim == "1":
        yeni = input("Tapşırıq: ")
        tapshiriqlar.append(yeni)
        print("Əlavə olundu")
    elif secim == "2":
        for t in tapshiriqlar:
            print("-", t)
    elif secim == "3":
        sil = input("Hansını silək? ")
        if sil in tapshiriqlar:
            tapshiriqlar.remove(sil)
            print("silindi")
        else:
            print("Belə tapşırıq yoxdur")
    elif secim == "4":
        print("Sağ ol!")
        break
    else:
        print("Yanlış seçim")
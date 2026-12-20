luget={}


while True:
    print("1. Əlavə et")
    print("2. Axtar")
    print("3. Hamısına bax")
    print("4. Çıxış")
    secim = input("Seçim: ")

    if secim == "1":
        soz = input("soz: ")
        tercume = input("tercume: ")
        luget[soz] = tercume
        print("Əlavə olundu")
    elif secim == "2":
        soz = input("Kimi axtarırsan? ")
        if soz in luget:
            print("tercume:", luget[soz])
        else:
            print("Belə adam yoxdur")   
    elif secim == "3":
        for soz in luget:
            print(soz, luget[soz])    
    elif secim == "4":
        print("Sağ ol!")
        break
    else:
        print("Yanlış seçim")            

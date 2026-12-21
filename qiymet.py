qiymet={}

while True:
    print("1. Məhsul əlavə et")
    print("2. Qiymət axtar")
    print("3. Hamısına bax")
    print("4. Çıxış")
    secim=input("secim:")

    if secim=="1":
        mehsul=input("Məhsulun adı: ")    
        if mehsul in qiymet:
            print("Bu məhsul artıq var")
        else:
            say = input("Qiymət: ")
            qiymet[mehsul] = say
            print("Əlavə olundu")
    elif secim=="2":
        mehsul = input("Hansı məhsulu axtarırsan? ")
        if mehsul in qiymet:
             print("Qiymət:", qiymet[mehsul])
        else:
            print("Belə məhsul yoxdur")
    elif secim=="3":
        for mehsul in qiymet:
            print(mehsul, qiymet[mehsul])
    elif secim=="4":
          print("Sağ ol!")
          break
    else:
        print("Yanlış seçim")
tapshiriqlar = []

def goster():
    for t in tapshiriqlar:
        print("-", t)

def elave_et(yeni):
    tapshiriqlar.append(yeni)
    print("Əlavə olundu")

def sil(ad):
    if ad in tapshiriqlar:
        tapshiriqlar.remove(ad)
        print("silindi")
    else:
        print("Belə tapşırıq yoxdur")

while True:
    print("1. Əlavə et")
    print("2. Siyahıya bax")
    print("3. Tapşırıq sil")
    print("4. Çıxış")
    secim = input("Seçim: ")

    if secim == "1":
        elave_et(input("Tapşırıq: "))
    elif secim == "2":
        goster()
    elif secim == "3":
        sil(input("Hansını silək? "))
    elif secim == "4":
        print("Sağ ol!")
        break
    else:
        print("Yanlış seçim")
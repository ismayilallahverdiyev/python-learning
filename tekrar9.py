tapsiriqlar = []

def goster():
    for t in tapsiriqlar:
        print("-", t)

def elave_et(yeni):
    tapsiriqlar.append(yeni)
    print("Əlavə olundu")

def sil(ad):
    if ad in tapsiriqlar:
        tapsiriqlar.remove(ad)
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
        yeni = input("Tapşırıq: ")
        elave_et(yeni)
    elif secim == "2":
        goster()
    elif secim == "3":
        ad = input("Hansını silək? ")
        sil(ad)
    elif secim == "4":
        print("Sağ ol!")
        break
    else:
        print("Yanlış seçim")
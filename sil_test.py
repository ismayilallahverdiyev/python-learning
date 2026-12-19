tapshiriqlar = ["Süd al", "Dərs et"]

sil = input("Hansını silək? ")

if sil in tapshiriqlar:
    tapshiriqlar.remove(sil)
    print("silindi")
else:
    print("Belə tapşırıq yoxdur")
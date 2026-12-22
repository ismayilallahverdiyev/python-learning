dostadi = input("Söz: ")

with open("dostlar.txt", "a", encoding="utf-8") as f:
    f.write(dostadi + "\n")

with open("dostlar.txt", "r", encoding="utf-8") as f:
    for setir in f:
        print(setir.strip())
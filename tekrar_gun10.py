filmler=input("adi yaz:")
say=0
with open("filmler.txt" , "a" , encoding="utf-8") as f:
  for setir in filmler:
    say=say+1
print("Cəmi:", say, "kitab")
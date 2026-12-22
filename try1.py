while True:
    try:
         parol=int(input("parolu daxil et:"))
         if parol==1234:
           print("dogrudur")
           break
         else:
             print("sehvdir")
    except:
        print("yeniden daxil et")         
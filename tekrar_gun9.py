kitablar={"roman" : "8" , "macera" : "9" , "rcl" : "10"}

while True:
    ad=input("kitabin adini qeyd edin:")
    if ad in kitablar:
        qiymet=int(kitablar[ad])
        break
    else:
        print("bele bir kitab yoxdur")

while True:
    try:
        say=int(input("nece kitab:"))
        print("umumi:", qiymet*say)
        break
    except ValueError:                       
        print("Ədəd yaz") 
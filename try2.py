while True:
   try:
     c=int(input())
     d=int(input())
     b=c/d
     print(d)
     break
   except ValueError:                     
      print("Ədəd yaz")
   except ZeroDivisionError:              
      print("Sıfıra bolmek olmaz")
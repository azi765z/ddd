son9=float(input("Biror son yozing: "))
son8= float(input("2-ci sonni kiriting: "))
if son9 > 0:
    print("Bu musbat son.")
elif son < 0:
    print("Bu manfiy son.")
else:
    print("Bu nolga teng.")
    
age=int(input("Yowingizni kiriting: "))
if age>=18: 
    print("xush kelibsiz")
elif age<18: 
 print("xali 18ga to'lmagansan lawa")
 
 
# son1=int(input("Brinchi sonni kiriting"))
son1=float(input("Son kiriting 1: "))
son2=float(input("Son kiriting 2: "))
if son1 > son2:
    print(f"{son1} {son2} ga qaraganda kattaroq.")
elif son1 < son2:
    print(f"{son2} {son1} ga qaraganda kattaroq.")
else:
    print("{son2} {son1} ga teng.")
    
   
loginparol=(input("login parolingizni kiriting: "))
parol=int(input("parolingizni kiriting: "))
if loginparol=="1394834" and parol==54269:
    print("Xush kelibsiz !")
else:
    print("Login yoki parol noto\'g\'ri")    

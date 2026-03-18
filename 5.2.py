stroka=""
slovo=""
while slovo != "stop":
    slovo=input("Введите слово:")
    if slovo=="stop":
        break
    if stroka=="":
        stroka=slovo + " "
    else:
        stroka+=slovo + " "
print(stroka)
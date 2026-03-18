n=int(input("Сколько слов вы будете вводить?"))
stroka=""
for i in range(n):
    slovo=input("Введите слово:")
    if stroka=="":
        stroka=slovo + " "
    else:
        stroka+=slovo + " "
print(stroka)

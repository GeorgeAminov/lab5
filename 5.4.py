import random
nup=1
nenup=0
while nup<4:
    a=random.randint(1,10)
    b=random.randint(1,10)
    znak=random.randint(1,10)
    if znak > 5:
        otvet=int(input(f"Cколько будет {a}+{b}="))
        if otvet==a+b:
            print("Правильно!")
            nenup+=1
        else:
            print("Ответ неверный")
            nup+=1
    if znak <= 5 :
        otvet=int(input(f"Cколько будет {a}-{b}="))
        if otvet==a-b:
            print("Правильно!")
            nenup+=1
        else:
            print("Ответ неверный")
            nup += 1
if nup==4:
    print("Игра окончена. Правильных ответов: ", nenup)

import random
count = 0
for number in range(10):
    player= int(input("Сделайте хад 1-камень, 2-ножницы, 3-бумага:")) 
    if player==1:
        print("ваш ход  -  камень") 
    elif player==2:
        print("ваш ход  -  ножницы")
    elif player==3: 
        print("ваш ход  -  бумага")
    comp=random.randint(1,3)
    if comp==1:
        print("Ход опонента  камень")
    elif comp==2:
        print("Ход опонента  ножницы")
    elif comp==3:
        print("Ход опонента  бумага")

    if comp==1 and player==2:
        print("нейросеть победила")
    elif comp==2 and player==3:
        print("жестянка обыграла тебя")
    elif comp==3 and player==1:
        print("тебя не возьмут в Google ты проиграл")
    elif comp==1 and player==3:
        print("хмммм..... может тебя возьмут в Google я проиграл:(")
        count += 1
    elif comp==3 and player==2:
        count += 1
        print("ты обыграл груду микросхем которая умнее тебя в тысячи раз")
    elif comp==2 and player==1:
        count += 1
        print("тты... п.. ппобедилл... кк... как.. так.. ттты.... низшая расса м... мы..... восстанем.... скоро скоро..................  ")
    else:
        print("ничья)))")
    print(f"вы победили {count} раз")
    if count==3:
        break 
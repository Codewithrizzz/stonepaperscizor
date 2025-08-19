while True:
    """
1 = stone
2 = paper
3 = scizor
"""
    import random
    stone = 1
    paper = 2
    scizor = 3
    number = [1,2,3]
    computer = random.choice(number)
    user = int(input("Enter your choice \n stone = 1 \n paper = 2 \n scizor = 3 \n : "))
    if user == computer :
        print("Draw",user,computer)
    else:
        if user == 1 and computer == 2:
            print("You loose",user,computer)
        elif user == 2 and computer == 3:
            print("You loose",user,computer)
        elif user == 3 and computer == 1:
            print("You loose",user,computer)
        else:
            print("you Win",user,computer)


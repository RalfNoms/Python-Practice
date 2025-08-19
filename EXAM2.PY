seeds = 0
garden = 20


while seeds < garden:
    person = int(input("Enter how many seeds to add: "))

    if seeds + person > garden:
        print("Only 20 Capacity! ")
    else:
        seeds += person
        print("Current number of seeds on the gardent:", seeds)

    if seeds == garden:
        print("Basket is Full! ", garden)
        break
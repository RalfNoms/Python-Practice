apples = 0
basket_capacity = 30


while apples < basket_capacity:
    person = int(input("Enter how many apples to add: "))

    if apples + person > basket_capacity:
        print("Only 30 the Capacity of the Basket!")
    else:
        apples += person
        print("Current number of apples in the basket:", apples)

    if apples == basket_capacity:
        print("Basket is Full! ", basket_capacity)
        break
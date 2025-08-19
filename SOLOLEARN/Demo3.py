#taking the weight as input
weight = int(input())

#complete the function
def shipping_cost(weight):
    cost = weight * 5
    return cost

#function call
cost = shipping_cost(weight)
print(cost)
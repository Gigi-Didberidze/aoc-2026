# program example: roygbv

# r - initial position
# instruction = r 
# travel = 6
# instruction = o 
# travel = 1
# instruction = y
# travel = 1
# instruction = g
# travel = 1
# instruction = b
# travel = 1
# instruction = v
# travel = 1
# total distance = 6 + 1 + 1 + 1 + 1 + 1 = 11

with open('input_01.txt', 'r') as f:
    ins = f.read().strip()

order = ["r", "o", "y", "g", "b", "v"]

travel = 0
position = "r"
for i in ins:
    if i == position:
        travel+=len(order) # in case the order changes later
    elif order.index(i) < order.index(position): # case where travel goes outside the list
        travel+=order.index(i) - order.index(position) + len(order)
        position = i
    else:
        travel+=order.index(i) - order.index(position)
        position = i
    
print(travel)


# part 1 solution as a function 
def distance(position, move):
    if move == position:
        return len(order)
    elif order.index(move) < order.index(position):
        return order.index(move) - order.index(position) + len(order)
    else:
        return order.index(move) - order.index(position)

with open('input_01.txt', 'r') as f:
    ins = f.read().strip()

order = ["r", "o", "y", "g", "b", "v"]

ins_best = ""

counts = {move: ins.count(move) for move in order} # putting the counts in dict for a better step simulation 

position = "r"
while any(count > 0 for count in counts.values()):
    best_move = ""
    best_distance = 0
    for move in order: # another iteration, but here we choose the best move based on largest distance that exists in counts
        if counts[move] == 0:
            continue
        move_distance = distance(position, move)
        if move_distance > best_distance:
            best_distance = move_distance
            best_move = move
    ins_best += best_move
    counts[best_move] -= 1
    position = best_move

travel = 0
position = "r"
for i in ins_best:
    travel += distance(position, i)
    position = i

print(travel)
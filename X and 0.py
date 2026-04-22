rows = 4
cols = 5
for i in range(rows):
    for j in range(cols):
        if j == 2:
            print("0", end = " ")
        else:
            print("X", end = " ")
    print()
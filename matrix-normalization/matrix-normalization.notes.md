OMGGGG 

x = [[2, 4],

     [3, 6]]

norm = []

for row in x:

    total = 0

    for num in row:

        total += abs(num)

    norm.append([total])

print(norm)
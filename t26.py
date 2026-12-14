import array

numbers = array.array('i', [10, 20, 30, 40])

numbers.append(50)

for i in numbers:
    print(i)
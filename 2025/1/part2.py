numbers = list(map(int, open('input.txt').readlines()))

count = {}

for i in numbers:
    count[i] = count.get(i, 0) + 1
    
total = 1
for i in range(3):
    largest = min(count, key=count.get)
    total *= largest
    count[largest] = 999

print(total)

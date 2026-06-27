import random

count_6 = 0
count_1 = 0
count_two_6s = 0

prev_roll = 0

for i in range(20):
    roll = random.randint(1, 6)
    print(roll, end=" ")

    if roll == 6:
        count_6 += 1

    if roll == 1:
        count_1 += 1

    if roll == 6 and prev_roll == 6:
        count_two_6s += 1

    prev_roll = roll

print("\n")
print("Number of times 6 was rolled:", count_6)
print("Number of times 1 was rolled:", count_1)
print("Number of times two 6s in a row occurred:", count_two_6s)
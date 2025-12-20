nums = []

for i in range(5):
    n = int(input("enter number: "))
    nums.append(n)

total = sum(nums)
avg = total / 5

print("plus:", total)
print("average:", avg)

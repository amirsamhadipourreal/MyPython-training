names = []

for i in range(5):
    name = input("enter name: ")
    names.append(name)

for n in names:
    if len(n) > 4:
        print(n)

f=open('table.txt','a')
n = int(input("Enter the value of n: "))
a = 1
while a <= 10:
    print(f"{n} * {a} = {n * a}")
    f.write(f"{n} * {a} = {n * a}")
    a += 1
print("successfully written")
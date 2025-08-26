f=open('myfile.txt','w')
f.write("Kunal is a cleaver boy")
print("succesfully writed")



f=open('table.txt','a')
n = int(input("Enter the value of n: "))
a = 1
while a <= 10:
    print(f"{n} * {a} = {n * a}")
    f.write(f"{n} * {a} = {n * a}")
    a += 1
print("successfully written")


f=open('table4.txt','a')

n = int(input("Enter the value of n: "))
a = 1
while a <= 10:
    print(f"{n} * {a} = {n * a}")
    f.write(f"{n} * {a} = {n * a}")
    a += 1
print("successfully written")



f=open('table9.txt','a')
n = int(input("Enter the value of n: "))
a = 1
while a <= 10:
    print(f"{n} * {a} = {n * a}")
    f.write(f"{n} * {a} = {n * a}")
    a += 1
print("successfully written")



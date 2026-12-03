print("  1 2 3 4 5 6 7 8 9")
for i in range(1 , 10):
    print(i , end=" ")
    for j in range(1 , 10 ):
        print(j * i , end=" ")
    print()

print("---*"*20)

for i in range(1 , 3):
        print(" " * (3-i) , end="*" * (2*i-1))
        print()

for i in range(3 , 0 , -1):
        print(" " * (3-i) , end="*" * (2*i-1))
        print()

print("---+"*20)

num1 = int(input("please enter a number : "))
num2 = int(input("please enter a number : "))

prime = []

for num in range(num1 , num2 + 1) :
    flag = 0

    for i in range(2 , num):
        if num % i == 0 :
            flag += 1
    if flag == 0 and num > 1 :
        prime.append(num)

print(prime)

print("="*50)

num = int(input("please enter a number : ")) 

i = 1 
total = 0

while i < num :
    if num % i == 0 :
        total += i 
    i += 1

if total == num :
    print("perfect number")
else :
    print("not perfect")

print("_*"*50)

n = int(input("please enter a number : ")) 

a = 0 
b = 1

for i in range(n) :
    print(a , end=" ")
    c = a + b 
    a = b
    b = c

print("+-+"*50)

numm = int(input("please enter a number : "))
reverse = 0

while numm > 0 :
    x = numm % 10
    reverse = reverse * 10 + x
    numm = numm // 10

print(reverse)

print("---!"*20)
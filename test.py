""" چاپ مربع با کارکتر ستاره"""
i = 1 
while i < 5 :
    print()
    j = 1
    while j < 5 :
        print("*" , end="  ")
        j += 1
    i += 1


print()
print("-"*70)

""" چاپ کردن اعداد 1 تا 11"""
i = 1 
while i < 11 :
    print(i)

    i += 1

print("-"*70)

"""چاپ کردن مثلث با کارکتر ستاره"""
i = 1 
while i < 6 :
    print()
    j = 1
    while j < i :
        print("*" , end=" ")
        j += 1
    i += 1
print("---&")

""" مشخص کردن کامل بودن اعداد """
number = int(input("please enter a number : "))

summ = 0 
i = 1
while i < number :
    if number % i == 0 :
        summ += i
    i += 1
if summ == number :
    print(f"{number} is perfect!")
else :
    print(f"{number} is not perfect!")
print("---%")

""" پیدا کردن اعداد اول ما بین دو عدد """
perfects = []
n1 = int(input("please enter a number : "))
n2 = int(input("please enter a number : "))

if n1 > n2 :
    spere = n1 
    n1 = n1 
    n2 = spere
i = n1
while i < n2 :
    summ = 0
    j = 1
    while j < i :
        if i % j == 0 :
            summ += j 
        j += 1
    if summ == i :
        perfects.append(i)
    i += 1
print(perfects)
print("---$")

""" پیدا کردن مجموع ارقام عدد """
number = int(input("please enter a number : "))
summ = 0 
i = 1 
while i <= number:
    summ += i
    i += 1 

print(summ)
print("---!")

""" پیدا کردن فاکتوریل """
num = int(input("please enter a number : "))
fact = 1
i = 1
while i <= num :
    fact *= i
    i += 1
print(f"{fact}!")
print("___+")

""" حدس کولاتز """
process = []
num = int(input("please enter a number : "))
while num != 1 :
    if num % 2 == 0 :
        num = num // 2 
    else :
        num = num * 3 + 1
    process.append(num)
print(process)
print("---*")

"""جدول ضرب 9 * 9 """
i = 1
while i <= 9 :
    j = 1 
    while j <= 9 :
        print(j *i , end=" ")
        j += 1
    print()
    i+=1

""" رسم لوزی با کارکتر ستاره """
i = 1
while i <= 3 :
    print(" " * (3-i) , end="*" * (2*i-1))
    print()
    i += 1
j = 1 
while j <= 2 :
    print(" " * j , end="*" * (5-2*j))
    print()
    j += 1

""" پیدا کردن اعداد اول ما بین دو عدد """

num1 = int(input("plesase enter a number : "))
num2 = int(input("please enter a number : "))

prime = []

i = num1
while i < num2 :
    flag = 0
    j = 2 
    while j < i :
        if i % j == 0 :
            flag += 1
        j += 1
    if flag == 0 and i > 1 :
        prime.append(i)
    i += 1

print(prime)


""" پیدا کردن عدد کامل """
num = int(input("please enter a number : "))

i = 1
total = 0 
while i < num :
    if num % i == 0 :
        total += i
    i += 1
if total == num :
    print("prefect number!")
else :
    print("not perfect!")


""" برعکس کردن عدد """
number = int(input("please enter a number : "))
reverse = 0
while number > 0 :
    i = number % 10
    reverse = reverse * 10 + i
    number = number // 10
print(reverse)

""" جدا کردن اعداد زوج و فرد """

n1 = int(input("please enter a number : "))
n2 = int(input("please enter a number : "))
evense = []
odss = []

i = n1
while i < n2 :
    if i % 2 == 0 :
        evense.append(i)
    else :
        odss.append(i)
    i += 1
print(evense)
print(odss)


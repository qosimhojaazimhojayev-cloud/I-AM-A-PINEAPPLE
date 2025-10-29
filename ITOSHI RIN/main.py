#1
s = 0
for i in range(1, 101):
    if i % 2 == 1:
        s = s + i
print(s)

#2
for i in range(1, 51):
    if i % 3 == 0:
        print(i)

#3
n = int(input("Son kiriting: "))
for i in range(1, 11):
    print(n * i)

#4
x = input("10 ta son kiriting: ").split()
for i in x:
    i = int(i)
    if i > 0:
        print(i)

#5
for i in range(1, 101):
    y = int(i**0.5)
    if y * y == i:
        print(i)

#6
n = int(input("Son kiriting: "))
gojo = 0
for i in range(1, n+1):
    print(i)
    gojo = gojo + i*i
print(gojo)

#7
text = input("Matn kiriting: ")
z = 0
for x in text:
    if x in "aeiou":
        z = z + 1
print(z)

#8
for i in range(1, 51):
    if i % 7 == 0:
        print(i)

#9
lst = input("List elementlarini kiriting: ").split()
maxi = int(lst[0])
for x in lst:
    x = int(x)
    if x > maxi:
        maxi = x
print(maxi)

#10
p = 1
for i in range(2, 21, 2):
    p = p * i
print(p)

#11
for i in range(1, 31):
    if i % 5 == 0:
        print(i)

#12
lst = input("List elementlarini kiriting: ").split()
for x in lst:
    x = int(x)
    if x < 0:
        print(x)

# 13
text = input("Matn kiriting: ")
raqamlar = ""

for belgi in text:
    if belgi in "0123456789":
        raqamlar = raqamlar + belgi

print("Matndan raqamlar:", raqamlar)


#14
for i in range(1, 51):
    if i % 13 == 0:
        print(i)


# 15
lst = input("List elementlarini kiriting: ").split()
lst = [int(x) for x in lst]

z = lst[0]

for x in lst:
    if x % 2 == 1 and x < z:
        z = x

print("Eng kichik toq son:", z)


#16
for i in range(3):
    for j in range(3):
        print("*", end=" ")
    print()

#17
for i in range(3, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

#18
lst1 = input("1-list: ").split()
lst2 = input("2-list: ").split()
for x in lst1:
    for y in lst2:
        print(x, y)

#19
n = int(input("Son kiriting: "))

if n > 0:
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            print(i * j, end=" ")
        print()
else:
    print("Musbat son kiriting!")


#20
for i in range(1, 21):
    print(i, i*i, i*i*i)

#21
n = int(input("Son kiriting: "))
for i in range(1, n + 1):
    print(i)

#22
n = int(input("Nechta son kiriting: "))
for i in range(n):
    x = int(input("Son kiriting: "))
    print(x)

#23
s = 0
for i in range(1, 101):
    s = s + i
print(s)

#24
n = int(input("Son kiriting: "))
s = 0
for x in str(n):
    s = s + int(x)
print(s)

#25
x = 1
while x <= 1000:
    print(x)
    x = x * 2

#26
for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()

#27
n = int(input("Son kiriting: "))
for i in range(1, n+1):
    for j in range(i):
        print("*", end=" ")
    print()

#28
for i in range(1, 11):
    for j in range(1, 11):
        print(i*j, end=" ")
    print()

#29
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()

#30
lst1 = input("1-list: ").split()
lst2 = input("2-list: ").split()
for x in lst1:
    for y in lst2:
        print(x, y)

#31
for i in range(1, 101):
    if i % 7 == 0:
        print(i)

#32
n = int(input("Son kiriting: "))
while n > 0:
    print(n)
    n = n - 1

#33
n = int(input("Son kiriting: "))
for i in range(1, n+1):
    if i % 2 == 1:
        print(i)

#34
n = int(input("Son kiriting: "))
if n % 2 == 0:
    print(n)

#35
n = int(input("Son kiriting: "))
for i in range(1, n+1):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

#36
n = int(input("Son kiriting: "))
while n != 0:
    print(n)
    n = int(input("Yangi son kiriting (0 to‘xtatadi): "))

#37
for i in range(1, 101):
    if i == 50:
        break
    print(i)

#38
lst = input("List elementlarini kiriting: ").split()
for x in lst:
    x = int(x)
    if x < 0:
        break
    print(x)

#39
text = input("Matn kiriting: ")
for x in text:
    if x == " ":
        break
    print(x, end="")
print()

#40
attempt = 0
while attempt < 3:
    password = input("Parol kiriting: ")
    if password == "1234":
        print("Welcome")
        break
    attempt = attempt + 1

#41
for i in range(1, 31):
    if i % 3 != 0:
        print(i)

#42
lst = input("List elementlarini kiriting: ").split()
for x in lst:
    if x.isalpha():
        print(x)

#43
for i in range(1, 51):
    if i % 2 == 1:
        print(i)

#44
text = input("Matn kiriting: ")
for x in text:
    if x in "aeiou":
        print(x)

#45
lst = input("List elementlarini kiriting: ").split()
for x in lst:
    x = int(x)
    if x > 0:
        print(x)

#46
n = int(input("Son kiriting: "))
i = 2
while i <= n:
    prime = True
    j = 2
    while j < i:
        if i % j == 0:
            prime = False
            break
        j = j + 1
    if prime:
        print(i)
    i = i + 1

#47
for i in range(1, 101):
    y = str(i)
    z = y[::-1]
    if y == z:
        print(i)

#48
text = input("Matn kiriting: ")
for x in text:
    if x.islower():
        print(x, end="")
print()

#49
for i in range(1, 51):
    y = int(i**0.5)
    if y*y == i:
        print(i)

#50
lst = input("List elementlarini kiriting: ").split()
for x in lst:
    x = int(x)
    count = 0
    for y in lst:
        y = int(y)
        if x == y:
            count = count + 1
    if count == 1:
        print(x)

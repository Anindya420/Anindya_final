# def func(r):
#     pi = 3.14
#     return pi * (r*r)

# print(func(5))


# print all the prime number berween 11 to 25

# prime = True

# a = int(input("Enter the value"))

# for item in range(2,a):
#     if a%item ==0:
#         prime = False
#         break

# if prime:
#     print("The number is prime")

# else:
#     print("The number is not a prime number")


# def func(n):
#     if n == 0:
#         return 0
#     elif n == 1 :
#         return 1 
#     else:
#         return func(n-1) + func(n-2)

# print(func(9))    


# a = input('Enter the value')


# for item in a :
#     print(f"Aschii value for the item is {ord(item)}")


# Sum of cube of first N natural numbers - Python

# num = int(input("Enter the vaue"))

# sum = 0 

# for item in range(num +1):
#     sum = sum + (item**3)

# print(sum)


# lower = int(input("Enter the number"))

# upper = int(input("Enter the numver"))

# for item in range(lower,upper+1):
#     if item>1:
#         for j in range(2,item):
#             if item%j ==0:
#                 break
#         else:
#             print(item)


# a = 12
# b = 45
# print(a+b)


# a = 12
# b = 34

# print(min(a,b))

# def func(num):
#     fact = 1 
#     for item in range(1,num + 1):
#         fact = fact * item
#     return fact

# print(func(6))    

# Simple Interest = (P x T x R)/100

# def func(p,t,r):
#     s = (p*t*r)/100
#     return s

# print(func(8,6,8))


# A = P(1 + R/100) t 
# # Compound Interest = A - P 


# def func(p,t,r):
#     a = p * (1+r/100) **t
#     s = a-p
#     return s 

# print(func(1200,2,5.4))
# Area = pi * r2

# def func(r):
#     pi = 3.14
#     return pi * (r**2)

# print(func(5))


# x = 11
# y = 26

# for item in range(x,y):
#     if item>1:
#         for j in range(2,item):
#             if item%j==0:
#                 break
#         else:
#             print(item)


# num = int(input('Enter the number'))

# prime = True

# for item in range(2,num):
#     if num%item ==0:
#         prime = False
#         break

# if prime:
#     print("The number is prime")

# else:
#     print("The number is not a prime number")


# def fibbo(n):
#     if n ==0:
#         return 0
#     elif n == 1 :
#         return 1 
#     else:
#         return fibbo(n-1) + fibbo(n-2)

# print(fibbo(9))    


# name = input("Give the value")

# for item in name :
#     print(f"The ascii value is {item}", ord(item))



# num = int(input("Enter the va;iue"))

# sum = 0

# for item in range(num+1):
#     sum = sum + (item**2)

# print(sum)

# def func(num):
#     sum = 0
#     for item in range(num+1):
#         sum = sum + (item**3)
#     return sum

# print(func(5))    

# lower = int(input("Enter the number"))
# upper = int(input("Enter the upper value"))

# for item in range(lower,upper+1):
#     if item>1:
#         for j in range(2,item):
#             if item%j==0:
#                 break
#         else:
#             print(item)    

# arr = [12, 3, 4, 15]
# print(sum(arr))

# arr = [10, 324, 45, 90, 9808]

# print(min(arr))

# arr = [1, 2, 3, 4, 5, 6]

# d = 2

# arr = arr[d:] + arr[:d]

# print(arr)

# arr = [12, 10, 5, 6, 52, 36]

# d = 2

# arr = arr[d:] + arr[:d]

# print(arr)

# a = [10, 20, 30, 40, 50]

# print(a[::-1])

# lst = [1, 2, 3, 4, 5]

# lst[0],lst[-1] =lst[-1],lst[0]

# print(lst)

# a = [10, 20, 30, 40, 50]

# def func(a):
#     a[0],a[4] = a[4],a[0]
#     return a 

# # print(func(a))

# a = [1, 2, 3, 4, 5]

# a.clear()

# print(a)


a = [1, 2, 3, 4, 5]

a.clear()

print(a)
# # positive ngative number 
# n = int(input())
# if n >0:
#     print("Positive")
# elif n<0:
#     print("Negative")
# else:
#     print("Zero")

# #  even odd
# n = int(input())
# if n % 2 ==0:
#     print("Even")
# else :
#     print('odd')

# #  Sum n natural no 
# n = int(input())
# sum  = 0
# for i in range (1 , n+1):
#     sum += i 
# print(sum) 

# num = 5
# print(int(num*(num+1)/2))

# def getSum(num):
#   if num == 1:
#     return 1
#   return num + getSum(num-1)

# num = 5
# print(getSum(num))

# #  sum of no in given range 
# a = int(input())
# b = int(input())

# sum = 0
# for i in range (a,b+1):
#     sum += i
# print(sum)

# #  greatest of 2 number 
# a = int(input())
# b = int(input())

# if a>b :
#     print("A is Greater ")
# elif a < b :
#     print("B is greater")
# else:
#     print("Equal")


# # greatest of 3 number 
# a = int(input())
# b = int(input())
# c = int(input())

# if a > b and a > c:
#     print("A is greater")
# elif b >c :
#     print("B is greater")
# elif a==b==c:
#     print("Equal")
# else:
#     print("C is greater")


# #  leap year or not 
# n = int(input())
# if n % 400 ==0 or (n%4==0 and n%100 !=0 ):
#     print("Leap year")
# else:
#     print("Not")


# # prime no 
# n = int(input())
# isp = True
# for i in range(2 , n//2):
#     if ( n % i == 0):
#         isp= False
#         break

# if isp:
#     print("Prime no")
# else:
#     print("Not")

#  sum of digit 
# n =101
# sum = 0
# while (n >0):
#     sum += n %10
#     n //=10
# print(sum)


# #  Reverse number 
# n = 5687
# n1 = str(n)
# print(n1[::-1])

# n = 789
# rev =0
# while(n >0):
#     ld = n % 10
#     rev = (rev * 10) + ld
#     n //= 10

# print(rev)

# #  palindrome number 
# def reverseno(n):
#     rev =0
#     while(n >0):
#         ld = n % 10
#         rev = (rev * 10) + ld
#         n //= 10
#     return rev 

# def palindrome (n):
#     if n == reverseno(n):
#         print("Yes Plaindrome")
#     else:
#         print("Not")

# palindrome(10)


# #  Armstrong 
# number = 371
# num = number
# digit, sum = 0, 0
# length = len(str(num))
# for i in range(length):
#   digit = int(num%10)
#   num = num/10
#   sum += pow(digit,length)
# if sum==number:
#   print("Armstrong")
# else:
#   print("Not Armstrong")
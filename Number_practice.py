# #even or odd 
n = 5
if n%2 == 0:
    print("Even")
else:
    print("Odd")
    

# # number is prime 
n = 10
i=2
isprime = False
while i < n/2 :
    if ( n % i == 0):
       isprime = True
       break 
    i+=1

if(isprime):
    print("Not Prime ")
else :
    print("Prime") 


# #fibonacci 
n = 5
f=1
for i in range(1, n+1 ):
    f*=i
print(f)


# # sum of digit of numbers 
n=123
sum = 0
while n > 0:
    ld = n%10 
    sum += ld 
    n//=10
print(sum)


# #Reverse a number 
n=1234
rev = 0 
while n > 0:
    ld = n%10
    rev = rev*10 +ld
    n//=10
print(rev)


# # palindrome 
n=125
rev = 0 
org =n 
while n >0:
    ld= n%10
    rev = rev *10 +ld 
    n //=10 
if(rev == org):
    print("Yes Palindrome")
else:
    print("No")


# #find largset and smallest digit in number 
n=9015
largest = 0
while n > 0:
    digit = n % 10
    if digit > largest:
        largest = digit
    n //= 10
print("Largest digit:", largest)

n = 43859
smallest = 9
while n > 0:
    digit = n % 10
    if digit < smallest:
        smallest = digit
    n //= 10

print("Smallest digit:", smallest)


#  Armstrong number 
n = 153
temp = n
result = 0

while n > 0:
    digit = n % 10
    result += digit ** 3
    n //= 10

if result == temp:
    print("Armstrong Number")
else:
    print("Not Armstrong")


# # Perfect number check
# # 👉 Perfect number = sum of divisors (excluding itself) = number
# # Example: 28 → 1+2+4+7+14 = 28
n = 28
sum_factors = 0
for i in range(1, n):
    if n % i == 0:
        sum_factors += i

if sum_factors == n:
    print("Perfect Number")
else:
    print("Not Perfect")


# #GCD of two numbers 
a, b = 36, 60
while b != 0:
    a, b = b, a % b
print("GCD:", a)

# # LCm(a,b) = a*b // gcd(a,b)
a, b = 36, 60

# Find GCD first
x, y = a, b
while y != 0:
    x, y = y, x % y
gcd = x

lcm = (a * b) // gcd
print("LCM:", lcm)


# #Count factors 
n = 12
count = 0

for i in range(1, n+1):
    if n % i == 0:
        print(i)
        count += 1

print("Number of factors:", count)


# print all prime number up to n 
n = 50
for num in range(2, n+1):
    prime = True
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            prime = False
            break
    if prime:
        print(num, end=" ")

# – To speed up his composition of generating unpredictable rhythms, Blue Bandit wants the list
#  of prime numbers available in a range of numbers.Can you help him out?
#  Write a java program to print all prime numbers in the interval [a,b] (a and b, both inclusive).
#  Note
#  Input 1 should be lesser than Input 2. Both the inputs should be positive. 
# Range must always be greater than zero.
#  If any of the condition mentioned above fails, then display “Provide valid input”
#  Use a minimum of one for loop and one while loop
#  Sample Input 1:
#  2
#  15
#  Sample Output 1:
#  2 3 5 7 11 13


n1 = int(input())
n2 = int(input())

for i in range(n1, n2 + 1):   # include n2
    if i > 1:   # primes start from 2
        isp = True
        for j in range(2, int(i**0.5) + 1):  # check divisors till sqrt(i)
            if i % j == 0:
                isp = False
                break
        if isp:
            print(i, end=" ")

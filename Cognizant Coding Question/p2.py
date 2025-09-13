#  Problem Statement – Ritik wants a magic board, which displays a character for a corresponding number for his
#  science project. Help him to develop such an application.
#  For example when the digits 65,66,67,68 are entered, the alphabet ABCD are to be displayed.
#  [Assume the number of inputs should be always 4 ]

#  Sample Input 1:
#  Enter the digits:
#  65
#  66
#  67
#  68

#  Sample Output 1:
#  65-A
#  66-B
#  67-C
#  68-D

print("Enter the digits : ")
n1 = int(input())
n2 = int(input())
n3 = int(input())
n4 = int(input())

print(n1 ,"-" ,chr(n1))
print(n2 ,"-" ,chr(n2))
print(n3 ,"-" ,chr(n3))
print(n4 ,"-" ,chr(n4))
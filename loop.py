#  loop in python 

#  Range function is used to generate a sequence of number 
# range(start , end , jump )


for i in range(1,6):  # excludng 6 1 2 3 4 5
    print(i)


i= 1
while (i<=5):
    print(i)
    i += 1

list = [1,2,4,"Diksha" , False]
i=0
while(i<len(list)):
    print(list[i])
    i += 1

str = "Hello World "
for i in range(0 , len(str)):
    print(str[i])
    
#  Tables 
n = int(input("Enter a number : "))
for i in range(1,11):
    print(n*i)



# ***************************************************************
#  for loop with else
l= [1,2,4]
for i in range(0, len(l)):
    print(l[i])
else:
    print('Done')



# ***********************************
# break statement   used to exit from loop
for i in range(100):
    if(i==10):
        break
    print(i)


#  continue : used to stop current itreration of loop and continue with next one 
#  skip this iteration 
for i in range(100):
    if(i==5):
        continue
    print(i)


#  Pass statement
# is a null statement . it instructs to do nothing 

l = [1,4,8]
for i in l:
    pass

print("Executed without throwing error")


#  print name that con satrts with s 
name = ["diksha" , "Sangita" ,"Soham" , "sakashi"]
for i in name :
    if( i.startswith('S') or i.startswith('s')):
        print(i)


# # check if number is prime or not
n = int(input("Enter the number : ")) 
for i in range (2 , n ):
    if(n %i) == 0 :
        print("Number is not prime ")
        break 
else: print("Prime")
    

# #  frist n natural number 
n = int(input("Enter the number : "))
sum = 0 
for i in range( 1 , n+1):
    sum += i
print(sum) 

# #  Factorial of given number 
# #  5!= 1*2*3*4*5
n = int(input("Enter the number : "))
f = 1
for i in range ( 1 , n+1):
    f *= i
print(f)


# #  Print * pattern 
n = int(input("Enter the number : "))
for i in range (1,n+1):
    print(" "*(n-i),end="")
    print("*"*(2*i-1),end="")
    print("")

#  table in reverse order 
n = int(input("Enter the number : ")) 
for i in range(1 ,11):
    print(n * (11-i))
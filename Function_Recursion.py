#  function is a set of instruction that can preform a specific task 
#  the task that preform repeadtly in program in written into function , 
#  reduce number of line of code 
'''
function defination 
def function_name ():
    // statement 1 ..
'''

#  call by function_name()


def greet ():
    name = input("Enter your Name : ")
    print(f"Good morning  {name}")

greet()

# ******************************************************************************
''' type of function 
    1 bulitin function : already created   len() , print() , range()
    2 user defined function : Defined by user 


    function with arguments 
 ''' 
#  by default parameters
def goodday(name , end="Thanks"):
    print(f"Good day {name} ")
    print(end)
goodday("diksha")

#  number of parameters 
def g (name , ending):
    print(f"{name}  " + ending)

g("Diksha" , "Nichat")
g("Om" , "Pradip")


# # *********************************************************
# '''Recursion is used to call itself , its  function stack  '''
def fact(n):
    if(n==1 or n==0):
        return 1 
    return n * fact(n-1) 

print(fact(5))

def sum_of_natural(n):
    if(n==1):
        return 1
    return sum_of_natural(n-1) + n 
print(sum_of_natural(5))
#  lambda function : Lambda Functions are anonymous functions means that the function is without a name
#  lambda is mainly used for short, anonymous functions that are needed only temporarily.


str = "diksha NIchat"
func = lambda x: x.upper()
print(func(str))

#  condition 
# n = lambda x: "Positive " if x>0 else "Negative" if x< 0 else "Zero"
# print(n(-5))

n= lambda x: "Even" if x %2  ==0 else "Odd"
print(n(2))
print(n(5))

# Using with List Comprehension
# Combining lambda with list comprehensions enables us to apply transformations to data in a concise way.

li = [lambda arg=x: arg * 10 for x in range(1, 5)]
for i in li:
    print(i())

# Using for Returning Multiple Results
calc = lambda x, y: (x + y, x * y)
res = calc(3, 4)
print(res)

'''Using with filter()
The filter() function in Python takes in a function
 and a list as arguments.
 This offers an elegant way to filter out all the elements of a sequence 
 "sequence", for which the function returns True.'''
n = [1, 2, 3, 4, 5, 6]
even = filter(lambda x: x % 2 == 0, n)
print(list(even))


'''Using with map()
 The function is called with a lambda function 
 and a new list is returned which contains all the lambda-modified 
 items returned by that function for each item.'''
a = [1, 2, 3, 4]
b = map(lambda x: x * 2, a)
print(list(b))
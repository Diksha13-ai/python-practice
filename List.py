#  List is mutable ds , we can change the list , 
# it is container which can contain all type of data int , float , string 
#  

# list =[1,2,3,12,4,5,6,7]

# # add ele 
# list.append(8)
# list.insert(0,0)
# list.extend([9,10,11])

# # Delete 
# list.pop()
# list.remove(0)  # remove specific ele 
# # list.clear()  # delete all ele 


# list.sort()
# list .reverse()

# take input from user 
n = int(input("Enter number of ele : "))
l =list( map(int , input().strip().split()))[:n]
print(l)
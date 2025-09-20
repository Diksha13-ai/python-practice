#  fine op , read and write 
#  to open or access the content of file open("filename" , 'mode') 
# by default mode is r 

f = open("file.txt","r")
data = f.read()
print(data)
f.close()


#  File write op 
str = " I am finishing my home-work"    
f = open("file.txt" ,'w')
f.write(str)
f.close()

# it overwrite the existing content add this one 


str = " I am finishing my home-work"    
f = open("Myfile.txt" ,'w')
f.write(str)
f.close()
#  it add new file and add content 


# append content without overwriting
str = "\n Ok , Good Night"    
f = open("Myfile.txt" ,"a")
f.write(str)
f.close()


#  with statement , dont want to close the file ,it automaticalluy close your file 
with open("file.txt") as f:
    print(f.read())


# to check a praticular string is present or not 
f= open("Myfile.txt")
content = f.read()
if("Good" in content):
    print("Yes Present !!")
else:
    print("Not at all")
f.close()

#  count how many time words is appreare
f= open("Myfile.txt")
content = f.read()
str = "o"
count =  content.count(str)
print(count)
f.close()

# #  Generate a table for a boy that can store on particular file 
def tables(n):
    result = ""
    for i in range(1, 11):
        result += str(n * i) + " "
    result += "\n\n"   # new line after each table
    return result
f = open("file.txt" ,'a')
for i in range(1,11):
    f.write(tables(i))    
f.close()


#  replace word with other strings 
with open ("Myfile.txt" ,"r") as f:
    content = f.read()

contentNew = content.replace("Good" , "Bad")

with open ("Myfile.txt" , "w" ) as f:
    f.write(contentNew)


words = ['Ok', 'Bad', 'am']
replacements = ['**', '111', '00']

# Read file
with open("Myfile.txt", "r") as f:
    content = f.read()

# Replace words one by one
for old, new in zip(words, replacements):
    content = content.replace(old, new)

# Write updated content back
with open("Myfile.txt", "w") as f:
    f.write(content)



# #  make a copy of file                **************************************
with open("file.txt") as f:
    content = f.read()

with open("CopyFile.txt", 'w') as f:
    f.write(content)


# Check content of both file 
with open("file.txt" ) as f:
    content1 = f.read()

with open("CopyFile.txt")  as f:
    content2 = f.read()

if(content1 == content2):
    print("Yes Same , identical ")
else:
    print("Not ")


# # Count vowels and consonants 
s1 = "Hello World"
cv =0 
cc =0 
for ch in s1 :
    if(ch in "AEIOUaeiou"):
        cv += 1 
    elif ch in " ":
        continue
    else:
        cc += 1 

print("Vowels ",cv ,"  Consonants ",cc)


# # Reverse String 
s2 = "Diksha"
print(s2[::-1])

# # check if string is plaindrome or not 
s3 = "naman"
if(s3 == s3[::-1]):
    print("Plaindrome")
else:
    print("Not Plain...")

# # remove all duplicates 
s4 = "Hello World"
s=""
for ch in s4 :
    if(ch not in s):
        s+=ch 
print(s)

# # remove all spaces from str 
s5 = " H Ello Wo rld "
r = ""
for ch in s5 :
    if ch not in " ":
        r+=ch
print(r)

#Capitalize the first and last letter of each word (dsa academy → DsA AcademY).
s6 = "dsa Academy "


# # replace all vowels with * 
s7 = "Hello World"
re = ""
for ch in s7 :
    if(ch in "AEIOUaeiou"):
        re +="*"
    else: 
        re += ch 
print(re)

# # Count how many digits are present in str 
s8 = "1Hello 254me"
c =0 
for ch in s8 :
    if(ch.isdigit()):
        c+=1
print(c)

# #Swap case (convert lowercase → uppercase and vice versa).
s9 = "DikSha nichAt"
res =""
for ch in s9 :
    if(ch.islower()):
        res += ch.upper()
    else:
        res+=ch.lower()
print(res)


# # print all substring in str 
s = "abcde"
for i in range(len(s)):
    for j in range(i+1, len(s)+1):
        print(s[i:j])


# #. Find the First Non-Repeated Character
s = "programming"
for ch in s:
    if s.count(ch) == 1:   # count how many times it appears
        print("First non-repeated character:", ch)
        break


# # Check if Two Strings are Anagrams
s1 = "listen"
s2 = "silent"
if sorted(s1) == sorted(s2):   # sort both strings
    print("Anagram")
else:
    print("Not Anagram")


# # Find frequecy of char 
s = "banana"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
print(freq)

# # count no of words 
text = "Python is amazing for placements"
words = text.split()
print("Number of words:", len(words))


# find longest word in sentances
text = "Python programming is amazing"
words = text.split()
longest = max(words, key=len)
print("Longest word:", longest)
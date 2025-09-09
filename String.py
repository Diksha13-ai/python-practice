# imutable string  : cant change or update but we perform opertions on existing str 
#index start from 0 starting , from ending index start from -1 

str = "Hello"
print(len(str))

print(str[0:3] ) # 0 to 2 excluding 3 
print(str[1:5])
print(str[0:5])
print(str[:4])
print(str[1:])


# negative slicing 
print(str[-5:-1])
# # convert the negative index in corresponding positive like h e l l o 
# #                                                           0 1  2 3 4
# #                                                           -5 -4 -3 -2 -1
print(str[0:4])

# Slicing with skip value 
word = "Amazing"
print(word[1:6:2])    # starting index , ending index , jumping 

num = "0123456789"
print(num[:8:2])
print(num[::3])
print(num[0:10:2])


#***************************************************
# String functions   Case sensetive 
#length 
n = "diksha nichat"
print(len(n))

# # endswith(char)     return true or false 
print(n.endswith("ha"))   # -- ture
print(n.endswith("HA") )  # --- false 


# Startswith(char) -- return true , false
print(n.startswith("Di"))
print(n.startswith("ksha"))

# capitalize   -- first letter capitile in sentence not for every words 
print(n.capitalize())


#s.lower() → converts to lowercase.
# s.upper() → converts to uppercase.
# s.title() → converts to title case (hello world → Hello World).
# s.capitalize() → first letter capitalized, rest lowercase.
# s.swapcase() → swaps case (Hello → hELLO).

print(n.lower())
print(n.upper())
print(n.title())
print(n.swapcase())

 #  Searching & Checking      ************************************************************
# s.find("sub") → returns index of substring, -1 if not found.
# s.index("sub") → same as find() but throws error if not found.
# s.count("sub") → counts occurrences of substring.
# s.startswith("abc") → checks if string starts with abc.
# s.endswith("xyz") → checks if string ends with xyz.

print(n.find("ks"))
print(n.index("i"))
print(n.index("sh"))
print(n.count("i"))
print(n.count("at"))


# 3. Validation (Boolean Checkers)     ***********************************************
# s.isalpha() → True if only alphabets.
# s.isdigit() → True if only digits.
# s.isalnum() → True if alphanumeric.
# s.isspace() → True if only spaces.
# s.islower() → True if all lowercase.
# s.isupper() → True if all uppercase.
# s.istitle() → True if title case.

n = " abc"
print(n.isalpha())
print(n.isdigit())
print(n.isalnum())
print(n.isspace())
print(n.islower())
print(n.isupper())
print(n.istitle())


# 4. Modification & Stripping       **************/***********************
# s.strip() → removes spaces from both ends.
# s.lstrip() → removes spaces from left.
# s.rstrip() → removes spaces from right.
# s.replace("old", "new") → replaces substring.

s= "  Hello World  "
print(s.strip())
print(s.lstrip())
print(s.rstrip())

print(s.replace("l" ,"D"))



# Splitting & Joining             ***********************************************
# s.split() → splits string by spaces into list.
# s.split(",") → splits by comma.
# s.rsplit(" ", 1) → splits from right (useful for last word).
# " ".join(list) → joins list into string with spaces.

print(s.split())
print(s.split("_"))
# print(s.rstrip(" ", 1))

no = "42"
print(no.zfill(5))  # → adds leading zeros (42 → 00042)

# len(s) → length of string.
# min(s) / max(s) → smallest / largest character (lexicographically).
# ord("A") → ASCII value (65).
# chr(65) → character from ASCII ('A').
# s.center(20, "*") → centers string with padding.

print(len(s))
print(min(s))
print(max(s))
print(ord("Z"))
print(chr(65))
print(s.center(10,"*"))


# escape seq character 
str = "Diksha is \'good\' gril \n  but have some \t  \"anger\"  issue "
print(str)

# \n = new line 
# \t  tab 
# \" \"  double quotes
# \' \' single qoutes
# =========================================
# PYTHON LIST – COMPLETE EXPLANATION
# =========================================

# List Python ka ek data type hota hai
# jisme hum multiple values ek hi variable me rakh sakte hain

# List square brackets [] me banti hai
# aur values comma se separate hoti hain


# List ki main khas baatein:

# 1) List ordered hoti hai
# Matlab values ka fixed order hota hai

# 2) List change ho sakti hai
# Matlab hum uske andar values add, remove ya update kar sakte hain

# 3) List multiple data types rakh sakti hai
# Number, string, boolean sab ek hi list me ho sakte hain

# 4) List me duplicate values allowed hoti hain


# Indexing:
# List ka har element ek index par hota hai
# Index 0 se start hota hai


# Negative indexing:
# -1 last element hota hai
# -2 second last


# Slicing:
# List ka chhota part nikal sakte hain
# start index se end index tak


# Length:
# len() function se pata chalta hai
# list me kitne elements hain


# List me change karna:
# Kisi index par new value assign karke
# purani value replace ho jati hai


# List ke use:
# - Data store karna
# - Students list
# - Marks list
# - Shopping items
# - Records


# List programming ka
# sabse zyada use hone wala data structure hai
# real projects me har jagah lists hoti hain

# =========================================
# LIST COMPREHENSION IN PYTHON
# =========================================

# List comprehension ek short aur powerful tareeqa hota hai
# list banane ka

# Iska kaam hota hai
# existing data se ek nayi list banana
# with condition aur logic


# List comprehension me:
# - loop hota hai
# - condition ho sakti hai
# - aur output ek hi line me banta hai


# Iska matlab:
# hum filtering, transformation aur looping
# sab ek jagah kar sakte hain


# Normal loop me:
# list banane ke liye
# bohot lines likhni parti hain

# List comprehension me:
# wahi kaam ek hi line me ho jata hai


# List comprehension ka fayda:
# - Code short hota hai
# - Code readable hota hai
# - Fast hota hai
# - Pythonic tareeqa hota hai


# List comprehension ka use:
# - Data filter karna
# - Data modify karna
# - New lists banana
# - Clean aur efficient code likhna


# Simple baat:
# list comprehension
# list + loop + condition ko
# ek hi line me combine karta hai


marks = [3, 5, 6]
print(marks)
print(type(marks))
print(marks[0])
print(marks[1])
print(marks[2])

list = [1, 5, 7, 'Ibrahim', True, False, 7, 8 ]
print(list)
print(list[-3:-4]) 
print(list[1:3:2]) 
# indexing in list same as string

# checking list element using if else AND USING IN KEYWORD 

if 'Ibrahim' in list:
    print("YES")
else:
    print("NO")

# Same thing applies for strings as well
 
if 'Ib' in 'Ibrahim':
    print("YES",'\n')
else:
    print("NO",'\n')

print('''"List Comprehention"''','\n')


lst = [i for i in range(5)]
print(lst)

# List Comprehention with if 

list2 = [i*i for i in range(20) if i%2==0]
print(list2)
# Python Strings - Basics

name = "Sravan "
city = "Mncl"
phone = "Samsung"

print(name)
print(city)
print(phone)

print(type(name))
print(type(city))
print(type(phone))



# ASCII / Unicode values

print(ord('A'))
print(ord('Z'))
print(ord('a'))
print(ord('0'))
print(ord('@'))

# Convert numbers into characters

print(chr(65))
print(chr(90))
print(chr(97))
print(chr(48))



name = "Sravan"

# Positive indexing
print(name[0])
print(name[1])
print(name[2])
print(name[3])

# Negative indexing
print(name[-1])
print(name[-2])
print(name[-3])



name = "Sravan Kumar"

print(name[0:6])
print(name[0:3])
print(name[3:6])
print(name[:6])
print(name[7:])
print(name[-5:])
print(name[::-1])
print(name[::2])

name = "Sravan"

name = "K" + name[1:]

print(name)


name = "hey, SrAVan lives in MNCL"

print(name.upper())

print(name.lower())

print(name.capitalize())

print(name.title())

print(name.swapcase())

print(name.casefold())


text = "   Sravan Kumar   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())


text = "******Sravan Kumar*****"

print(text.strip("*"))
print(text.lstrip("*"))
print(text.rstrip("*"))

text = "I like Samsung phone"

result = text.replace("Samsung", "Apple")

print(result)
print(text)


text = "K*u*m*a*r"

result = text.replace("*", "")

print(result)

text = "Sravan#Kumar#lives#in#Mncl"

result = text.replace("#", " ")

print(result)





text = "S*r*a*v*a*n#K*U*M*A*R"

result = text.replace("*", "")
result = result.replace("#", " ")
result = result.title()

print(result)


name = "Apple"

result = "-".join(name)

print(result)


phone = "Apple"

print("-".join(phone))
print("#".join(phone))
print(" ".join(phone))
print("123".join(phone))


names = ["Sravan", "Kumar", "lives", "in", "Mncl"]

print(" ".join(names))
print("-".join(names))
print(",".join(names))


text = "Python is very powerful"

words = text.split()

result = "-".join(words)

print(words)
print(result)



text = "Python is very powerful"

print(text.split())
print(text.split(" "))
print(text.split(" ", 1))
print(text.split("o"))


text = "Python\nJava\nFastAPI\nReact"

print(text.splitlines())




text = "Python-is-very-powerful"

print(text.split("-", 1))
print(text.rsplit("-", 1))
print(text.rsplit("-", 2))


text = "Python is powerful and Python is easy"

print(text.find("Python"))
print(text.find("powerful"))
print(text.find("Java"))
print(text.find("o"))


text = "Python is powerful and Python is easy"

print(text.index("Python"))
print(text.index("powerful"))
print(text.index("easy"))



text = "Python is powerful and Python is easy"

print(text.count("Python"))
print(text.count("is"))
print(text.count("o"))
print(text.count("Java"))

text = "Python is powerful"

print(text.startswith("Python"))
print(text.startswith("Java"))
print(text.endswith("powerful"))
print(text.endswith("easy"))



text1 = "Python"
text2 = "12345"
text3 = "Python123"
text4 = "Python 123"

print(text1.isalpha())
print(text2.isdigit())
print(text3.isalnum())
print(text4.isalnum())

text1 = " "
text2 = "Python"
text3 = "PYTHON"
text4 = "Python 123"

print(text1.isspace())
print(text2.islower())
print(text3.isupper())
print(text4.islower())



text1 = "Python Is Powerful"
text2 = "python is powerful"
text3 = "12345"
text4 = "½"

print(text1.istitle())
print(text2.istitle())
print(text3.isnumeric())
print(text4.isnumeric())



name = "Sravan"
age = 25
course = "Python"

print(f"My name is {name}")
print(f"I am {age} years old")
print(f"My name is {name} and I am learning {course}")



name = "Sravan"
age = 25
course = "Python"

print("My name is {} and I am {} years old".format(name, age))
print("I am learning {}".format(course))
print("My name is {0}, I am {1} years old, and I learn {2}".format(name, age, course))

print("Hello\nPython")
print("Hello\tPython")
print("It's a Python language")
print("He said \"Hello\"")
print("Python\\Developer")


print("Python\nDeveloper")
print(r"Python\nDeveloper")

print("C:\new_folder\test")
print(r"C:\new_folder\test")


text = "Python"

encoded = text.encode("utf-8")
decoded = encoded.decode("utf-8")

print(encoded)
print(type(encoded))
print(decoded)
print(type(decoded))

text = "Python"

reversed_text = text[::-1]

print(reversed_text)

text = "madam"

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not a palindrome")


    text = "python"

for char in text:
    print(char, ":", text.count(char))


    text = "python"

for char in text:
    print(char, ":", text.count(char))

    email = "sravan@gmail.com"

if "@" in email and "." in email:
    print("Valid email")
else:
    print("Invalid email")



password = "Python@123"

if len(password) >= 8 and any(c.isupper() for c in password) and any(c.islower() for c in password) and any(c.isdigit() for c in password):
    print("Strong password")
else:
    print("Weak password")





    
usernames = [
    "Sravan_123",
    "John",
    "123Sravan",
    "Sravan Kumar",
    "Sravan@123",
    "Python_Dev"
]

for username in usernames:
    if (
        len(username) >= 5
        and username[0].isalpha()
        and username.replace("_", "").isalnum()
    ):
        print(username, "-> Valid")
    else:
        print(username, "-> Invalid")
        text = "programming"







text = "programming"

max_count = 0
most_frequent = ""

for char in text:
    count = text.count(char)

    if count > max_count:
        max_count = count
        most_frequent = char

print("Most frequent character:", most_frequent)
print("Frequency:", max_count)




text = "Python is powerful"
vowels = 0
consonants = 0

for char in text.lower():
    if char.isalpha():
        if char in "aeiou":
            vowels += 1
        else:
            consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)





text = "python programming is very interesting"

words = text.split()

reversed_words = []

for word in words:
    reversed_words.append(word[::-1])

result = " ".join(reversed_words)

print(result)



text = "python programming is very interesting"

result = text.title()

print(result)






text = "   Python     Programming    is   fun   "

result = " ".join(text.split())

print(result)





text = "Python programming is very interesting"

word1 = "listen"
word2 = "silent"

if sorted(word1) == sorted(word2):
    print("Anagrams")
else:
    print("Not Anagrams")





text = "Python programming is very interesting"

words = text.split()

longest_word = ""

for word in words:
    if len(word) > len(longest_word):
        longest_word = word

print("Longest word:", longest_word)
print("Length:", len(longest_word))




text = "programming"
result = ""

for char in text:
    if char in "aeiou":
        result += "*"
    else:
        result += char

print(result)







text = "python is easy and python is powerful"

result = ""

for char in text:
    if not char.isdigit():
        result += char

print(result)







text = "python is easy and python is powerful"

words = text.split()
frequency = {}

for word in words:
    if word in frequency:
        frequency[word] += 1
    else:
        frequency[word] = 1

for word, count in frequency.items():
    print(word, ":", count)



    text = "programming"

for char in text:
    if text.count(char) == 1:
        print("First non-repeating character:", char)
        break




text = "programming"

if text.isalpha():
    print("Only alphabets")
else:
    print("Contains non-alphabet characters")






    text = "programming"
checked = ""

for char in text:
    if char in checked:
        print("First repeated character:", char)
        break
    checked += char



    import string

text = "Hello, Python! How are you?"
result = ""

for char in text:
    if char not in string.punctuation:
        result += char

print(result)




text = "abcabcbb"

longest = ""
current = ""

for char in text:
    if char in current:
        current = current[current.index(char) + 1:]

    current += char

    if len(current) > len(longest):
        longest = current

print("Longest substring:", longest)
print("Length:", len(longest))






first = "Python"
second = "Programming"

result = first + " " + second

print(result)



text = "Python "

result = text * 3

print(result)


text = "Python Programming"







a = "Apple"
b = "Banana"

print(a < b)
print(a > b)
print("A" < "a")





text = "Hello Python 123 @#$"

digits = 0
spaces = 0
special = 0

for char in text:
    if char.isdigit():
        digits += 1
    elif char.isspace():
        spaces += 1
    elif not char.isalnum():
        special += 1

print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)


text = "Hello Python"

vowels = 0
consonants = 0

for char in text.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)



# Exercise 18: Count uppercase and lowercase
text = "Hello Python WORLD"
uppercase = 0
lowercase = 0

for char in text:
    if char.isupper():
        uppercase += 1
    elif char.islower():
        lowercase += 1

print("Uppercase:", uppercase)
print("Lowercase:", lowercase)


# Exercise 19: Count digits, spaces and special characters
text = "Hello Python 123 @#$"
digits = 0
spaces = 0
special = 0

for char in text:
    if char.isdigit():
        digits += 1
    elif char.isspace():
        spaces += 1
    elif not char.isalnum():
        special += 1

print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special)


# Exercise 20: Count vowels and consonants
text = "Hello Python"
vowels = 0
consonants = 0

for char in text.lower():
    if char in "aeiou":
        vowels += 1
    elif char.isalpha():
        consonants += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
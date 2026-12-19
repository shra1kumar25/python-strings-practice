# Python Strings Practice

## 1. Project Overview

**Project Name:** Python Strings Practice  
**GitHub Repository:** https://github.com/shra1kumar25/python-strings-practice  
**Branch:** `main`  
**Main File:** `01_strings_concepts.py`  
**Environment:** WSL Ubuntu + VS Code

### Objective

To understand Python strings from beginner to advanced level through practical coding exercises.

This project covers:
- String creation and manipulation
- Indexing and slicing
- String methods and operators
- Character and word processing
- String validation
- Searching and comparison
- Palindrome and anagram problems
- Character and word frequency
- Pattern-based string problems

---

## 2. Technology Stack

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| VS Code | Code editor |
| WSL Ubuntu | Linux development environment |
| Git | Version control |
| GitHub | Source code hosting |
| Terminal | Running Python programs |

### Development Commands

Check Python version:

```bash
python3 --version
```

Open the project:

```bash
cd ~/python-strings
code .
```

Run the Python file:

```bash
python3 01_strings_concepts.py
```

---

## 3. Python String Fundamentals

### 3.1 String Creation

Strings can be created using single quotes, double quotes, or triple quotes.

```python
name = "Sravan"
language = 'Python'
message = """I am learning Python"""
```

### 3.2 String Formatting

Using f-strings:

```python
name = "Sravan"
age = 25
language = "Python"

print(f"My name is {name} and I am {age} years old")
print(f"I am learning {language}")
```

**Output:**

```text
My name is Sravan and I am 25 years old
I am learning Python
```

**Concepts:** Variables, string interpolation, f-strings.

### 3.3 String Concatenation

```python
name = "Sravan"
age = 25
language = "Python"

print("My name is " + name + ", I am " + str(age) + " years old, and I learn " + language)
```

**Output:**

```text
My name is Sravan, I am 25 years old, and I learn Python
```

**Concepts:** Concatenation using `+`, type conversion using `str()`.

### 3.4 String Indexing

```python
name = "Kumar Makala"

print(name[0])
print(name[1])
print(name[-1])
```

**Concepts:**
- Positive indexing starts at zero.
- Negative indexing starts from the end.
- Strings are sequences of characters.

### 3.5 String Immutability

```python
name = "Sravan"

name[0] = "S"
```

**Output:**

```text
TypeError: 'str' object does not support item assignment
```

**Concept:** Python strings are immutable. Their individual characters cannot be modified directly.

### 3.6 String Slicing

```python
text = "Hello Python"

print(text[0:5])
print(text[6:])
print(text[:5])
print(text[::-1])
```

**Output:**

```text
Hello
Python
Hello
nohtyP olleH
```

**Concepts:** Start, stop, step, negative slicing, string reversal.

---

## 4. String Methods and Manipulation

### 4.1 Case Conversion

```python
text = "python is powerful"

print(text.upper())
print(text.title())
print(text.replace("python", "FastAPI"))
```

**Output:**

```text
PYTHON IS POWERFUL
Python Is Powerful
FastAPI is powerful
```

**Methods:** `upper()`, `lower()`, `title()`, `capitalize()`, `swapcase()`.

### 4.2 Removing Whitespace

```python
text = "   Hello Python   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())
```

**Concepts:** Removing leading and trailing whitespace.

### 4.3 Splitting and Joining

```python
text = "Hello Python"

words = text.split()
print(words)

result = "-".join(words)
print(result)
```

**Output:**

```text
['Hello', 'Python']
Hello-Python
```

### 4.4 Replacing Text

```python
text = "Python is easy"

print(text.replace("easy", "powerful"))
```

**Output:**

```text
Python is powerful
```

### 4.5 Searching Within Strings

Important methods:

- `find()`
- `index()`
- `count()`
- `startswith()`
- `endswith()`

Example:

```python
text = "Python is powerful"

print(text.find("is"))
print(text.count("o"))
print(text.startswith("Python"))
print(text.endswith("powerful"))
```

### 4.6 String Validation

Important methods:

- `isalpha()`
- `isdigit()`
- `isalnum()`
- `isspace()`
- `islower()`
- `isupper()`
- `istitle()`

Example:

```python
print("Sravan".isalpha())
print("123".isdigit())
print("Python123".isalnum())
```

**Output:**

```text
True
True
True
```

---

## 5. Escape Sequences and Raw Strings

### 5.1 Escape Sequences

```python
print("Hello\nPython")
print("Hello\tPython")
print("It's a Python language")
print('He said "Hello"')
print("Python\\Developer")
```

**Concepts:**
- `\n` – New line
- `\t` – Tab
- `\\` – Backslash
- `\'` – Single quote
- `\"` – Double quote

### 5.2 Raw Strings

```python
path = r"C:\new_folder\test"

print(path)
```

**Output:**

```text
C:\new_folder\test
```

**Concept:** Raw strings prevent most backslash escape processing. Useful for Windows paths and regular expressions.

---

## 6. ASCII, Unicode, Encoding and Decoding

### 6.1 Character to ASCII/Unicode Number

```python
print(ord("A"))
print(ord("a"))
```

### 6.2 Number to Character

```python
print(chr(65))
print(chr(97))
```

**Concepts:** `ord()` converts a character to its Unicode code point; `chr()` converts a code point to a character.

### 6.3 Encoding

```python
text = "Python"

result = text.encode()

print(result)
print(type(result))
```

**Output:**

```text
b'Python'
<class 'bytes'>
```

### 6.4 Decoding

```python
data = b"Python"

result = data.decode()

print(result)
print(type(result))
```

**Output:**

```text
Python
<class 'str'>
```

**Concepts:** Unicode strings, bytes, encoding, decoding.

---

## 7. Practical String Programming Exercises

### Exercise: Reverse a String

```python
text = "Python"

print(text[::-1])
```

**Output:**

```text
nohtyP
```

### Exercise: Check Palindrome

```python
text = "madam"

if text == text[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")
```

**Output:**

```text
Palindrome
```

### Exercise: Remove Digits From a String

```python
text = "python is easy and python is powerful"

result = ""

for char in text:
    if not char.isdigit():
        result += char

print(result)
```

**Output:**

```text
python is easy and python is powerful
```

### Exercise: Count Word Frequency

```python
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
```

**Output:**

```text
python : 2
is : 2
easy : 1
and : 1
powerful : 1
```

**Concepts:** `split()`, dictionaries, loops, conditional statements, frequency counting.

### Exercise: Character Frequency

```python
text = "madam"
frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

for char, count in frequency.items():
    print(char, ":", count)
```

**Concept:** Dictionary-based character counting.

### Exercise: Find Most Frequent Character

```python
text = "programming"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

most_frequent = max(frequency, key=frequency.get)

print("Most frequent character:", most_frequent)
print("Frequency:", frequency[most_frequent])
```

**Output:**

```text
Most frequent character: r
Frequency: 2
```

### Exercise: Count Vowels and Consonants

```python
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
```

**Output:**

```text
Vowels: 3
Consonants: 8
```

### Exercise: Reverse Words in a Sentence

```python
text = "Python programming is very interesting"

words = text.split()
result = " ".join(words[::-1])

print(result)
```

**Output:**

```text
interesting very is programming Python
```

### Exercise: Convert Text to Title Case

```python
text = "python programming is very interesting"

print(text.title())
```

**Output:**

```text
Python Programming Is Very Interesting
```

### Exercise: Check Anagrams

```python
text1 = "listen"
text2 = "silent"

if sorted(text1) == sorted(text2):
    print("Anagrams")
else:
    print("Not Anagrams")
```

**Output:**

```text
Anagrams
```

### Exercise: Find Longest Word

```python
text = "Python programming is fun"

words = text.split()
longest = max(words, key=len)

print("Longest word:", longest)
print("Length:", len(longest))
```

**Output:**

```text
Longest word: programming
Length: 11
```

### Exercise: Replace Vowels With Asterisk

```python
text = "programming"

result = ""

for char in text:
    if char in "aeiou":
        result += "*"
    else:
        result += char

print(result)
```

**Output:**

```text
pr*gr*mm*ng
```

### Exercise: First Non-Repeating Character

```python
text = "python"

for char in text:
    if text.count(char) == 1:
        print("First non-repeating character:", char)
        break
```

**Output:**

```text
First non-repeating character: p
```

### Exercise: Check Only Alphabets

```python
text = "Python"

if text.isalpha():
    print("Only alphabets")
else:
    print("Contains other characters")
```

**Output:**

```text
Only alphabets
```

### Exercise: First Repeated Character

```python
text = "programming"
seen = set()

for char in text:
    if char in seen:
        print("First repeated character:", char)
        break
    seen.add(char)
```

**Output:**

```text
First repeated character: r
```

### Exercise: Remove Duplicate Characters

```python
text = "Hello Python How are you"

result = ""

for char in text:
    if char not in result:
        result += char

print(result)
```

**Concept:** Membership testing and preserving first occurrence order.

### Exercise: Longest Substring Without Repeating Characters

```python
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
```

**Output:**

```text
Longest substring: abc
Length: 3
```

---

## 8. String Comparison

```python
a = "Apple"
b = "Banana"

print(a < b)
print(a > b)
print("A" < "a")
```

**Output:**

```text
True
False
True
```

**Concepts:**
- Lexicographical comparison
- Unicode code point comparison
- Case-sensitive string comparisons
- Comparison operators: `<`, `>`, `==`, `!=`

---

## 9. String Validation Exercises

### Email Validation

A basic email-format validation exercise was implemented.

**Observed output:**

```text
Valid email
```

### Password Strength Validation

A basic password-strength checking exercise was implemented.

**Observed output:**

```text
Strong password
```

### Username Validation

```text
Sravan_123 -> Valid
John -> Invalid
123Sravan -> Invalid
Sravan Kumar -> Invalid
Sravan@123 -> Invalid
Python_Dev -> Valid
```

**Concepts:** String methods, conditional logic, character validation, regular-expression-style validation.

---

## 10. String Comparison and Advanced Practice Inventory

Additional practical topics present in the practice file/history:

- String reversal
- Palindrome checking
- Character frequency
- Most frequent character
- First non-repeating character
- First repeated character
- Word frequency
- Removing digits
- Removing duplicate characters
- Vowel and consonant counting
- Anagram checking
- Longest word
- Vowel masking
- Username validation
- Email validation
- Password strength validation
- Longest substring without repeating characters

---

## 11. Latest Exercises Completed

### Exercise 18 – Count Uppercase and Lowercase

```python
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
```

**Output:**

```text
Uppercase: 7
Lowercase: 9
```

### Exercise 19 – Count Digits, Spaces and Special Characters

```python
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
```

**Output:**

```text
Digits: 3
Spaces: 3
Special characters: 3
```

### Exercise 20 – Count Vowels and Consonants

```python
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
```

**Output:**

```text
Vowels: 3
Consonants: 8
```

---

## 12. Important Python String Methods Reference

| Method | Purpose |
|---|---|
| `upper()` | Convert to uppercase |
| `lower()` | Convert to lowercase |
| `title()` | Convert to title case |
| `capitalize()` | Capitalize first character |
| `swapcase()` | Reverse letter case |
| `strip()` | Remove surrounding whitespace |
| `lstrip()` | Remove left whitespace |
| `rstrip()` | Remove right whitespace |
| `split()` | Split string into a list |
| `join()` | Join iterable elements |
| `replace()` | Replace characters or text |
| `find()` | Find substring position |
| `index()` | Find substring position |
| `count()` | Count occurrences |
| `startswith()` | Check starting text |
| `endswith()` | Check ending text |
| `isalpha()` | Check alphabetic characters |
| `isdigit()` | Check digits |
| `isalnum()` | Check letters and digits |
| `isspace()` | Check whitespace |
| `isupper()` | Check uppercase |
| `islower()` | Check lowercase |
| `istitle()` | Check title case |
| `encode()` | Convert string to bytes |
| `ord()` | Character to Unicode number |
| `chr()` | Unicode number to character |

---

## 13. Important Python Concepts Learned

| Concept | Practical application |
|---|---|
| Variables | Store strings and counters |
| Data types | `str`, `int`, `bytes`, `list`, `dict`, `set` |
| Indexing | Access individual characters |
| Slicing | Extract and reverse strings |
| Immutability | Understand why strings cannot be changed directly |
| Loops | Process each character |
| Conditions | Validate and classify characters |
| Functions and methods | Perform string operations |
| Dictionaries | Store character and word frequencies |
| Sets | Track previously seen characters |
| List operations | Split and sort words or characters |
| Membership operators | Check character presence |
| Comparison operators | Compare strings |
| Type conversion | Convert numbers to strings |
| Encoding | Convert strings into bytes |
| Decoding | Convert bytes into strings |

---

## 14. Git and GitHub Implementation

**Repository:** `shra1kumar25/python-strings-practice`

**Branch:** `main`

**Final file name:** `01_strings_concepts.py`

### Git Commands Used

Check repository status:

```bash
git status
```

Stage changes:

```bash
git add 01_strings_concepts.py
```

Review staged changes:

```bash
git diff --cached
```

Commit changes:

```bash
git commit -m "Add Python string practice exercises"
```

Push changes:

```bash
git push origin main
```

Rename the original file:

```bash
git mv 01_string_basics.py 01_strings_concepts.py
```

### GitHub Milestones

- Practised string concepts and practical exercises.
- Added Exercises 18–20.
- Committed and pushed the practice code.
- Connected the work to the dedicated `python-strings-practice` repository.
- Renamed the main practice file to `01_strings_concepts.py`.
- Pushed the rename to GitHub.

**Recorded commits:**
- `9429a44` – Exercises 18–20 pushed.
- `0028139` – File rename pushed.

---

## 15. Learning Progress

### Completed Topics

- [x] String creation and formatting
- [x] String concatenation
- [x] Indexing and slicing
- [x] String immutability
- [x] String methods
- [x] Escape sequences and raw strings
- [x] ASCII and Unicode
- [x] Encoding and decoding
- [x] String reversal and palindrome
- [x] String searching and comparison
- [x] Character and word frequency
- [x] Vowels and consonants
- [x] Anagrams
- [x] Longest word
- [x] Character validation
- [x] Email and password validation
- [x] Username validation
- [x] Longest substring problem
- [x] Uppercase and lowercase counting
- [x] Digit, space and special-character counting

### Next Practice Exercise

**Exercise 25 – Longest Substring Without Repeating Characters**

Input:

```python
text = "abcabcbb"
```

Expected output:

```text
Longest substring: abc
Length: 3
```

---

## 16. Project Outcome

By completing this project, I have developed practical knowledge of Python string manipulation, validation, searching, character processing, and problem-solving.

I have also practised writing Python programs, testing them through the Linux terminal, maintaining code with Git, and pushing implementations to GitHub.

**Repository:** https://github.com/shra1kumar25/python-strings-practice

**Main file:** `01_strings_concepts.py`

**Next learning goal:** Complete the remaining string exercises, then move to Python logging modules.

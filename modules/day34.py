# Regex (Regular expression) Module

# Regular expressions are powerful tools(module) embedded in python which is mainly used to find a pattern within a given string or statements or files and we mainly use it for text manipulation.

'''a='codegnan is in vja'
print(a)'''

'''a='codegnan\nis\tinvja'
print(a)'''

# rstring
'''a=r'codegnan\nis\tinvja'
print(a)'''

# compile(), Search(), findall(), spilt(),sub()

# Sequence characters
'''
\w --> it matches alphanumeric characters (a-z, A-z, 0-9) and underscore (_)
\W --> it matches non-aplhanumeric characters
\d --> it matches digits(0-9)
\D --> it matches non-digits
\s --> it Represents whitespace characters(space, tab, newline)
\S --> it Represents non-whitespace characters

'''

# compile() : used for compiling a regex pattern into a regex object which can be used for matching using its match(), search() and other methods.
import re

# a="mat map maths code cash cap mug dog donkey money"
'''b=re.compile(r"m\w")
print(b)

b=re.compile(r"m\w\w")
print(b)'''

# search(): used to search for a pattern in a string and returns the first occurence of the pattern if found, otherwise returns None
'''c=b.search(a)
print(c)'''

'''d=re.search(r"m\w+",a)
print(d)'''

# findall(): used to find all the occurences of a pattern in a string and return them as a list of strings. If no match is found, it returns an empty list.
'''e=re.findall(r"m\w+",a)
print(e)
print(*e)'''

# b=re.findall(r"m\w+",a)
# print(b)

'''b=re.compile(r"c\w+")
print(b)

b=re.search(r"c\w+",a)
print(b)

b=re.findall(r"c\w+",a)
print(b)'''

'''b=re.compile(r"d\w+")
print(b)

b=re.search(r"d\w+",a)
print(b)

b=re.findall(r"d\w+",a)
print(b)'''

# spilt(): used to split the string into a list of substrings based on a specified pattern. It returns a list of strings.

# a="mat map maths code cash cap mug dog donkey money"
'''x=re.split(r"m",a)
print(x)

y=re.split(r"\s",a)
print(y)

x=re.split(r"m\s",a)
print(x)

y=re.split(r"\S",a)
print(y)

x=re.split(r"m\S",a)
print(x)
'''

# sub(): used to replace all the occurences of a pattern in a string with a specified replacement string. It returns a new string with the replacements made.
'''x=re.sub(r"m", "M",a)
print(x)

x=re.sub(r"maths", "Science",a)
print(x)'''

# a="math 8 8.6 9 10.5 11 12.3 13.4 14.5 15.6 16.7 17.8 18.9 19.0"
'''x=re.search(r"\d",a)
print(x)

x=re.findall(r"\d",a)
print(x)
print(*x)

x=re.search(r"\D",a)
print(x)

x=re.findall(r"\D",a)
print(x)
print(*x)'''

# x=re.search(r"\d+",a)
# print(x)

# x=re.findall(r"\d+",a)
# print(x)
# print(*x)

# x=re.search(r"\D+",a)
# print(x)

# x=re.findall(r"\D+",a)
# print(x)
# print(*x)

'''a="year 2026 month 12 date 1"
b=re.findall(r"\d",a)
print(b)

b=re.findall(r"\d+",a)
print(b)

b=re.findall(r"\D",a)
print(b)

b=re.findall(r"\D+",a)
print(b)'''




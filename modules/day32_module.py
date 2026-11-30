# Math Module
'''import math

print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,4))
print(math.tan(45))
print(math.sin(30))
print(math.cos(60))
print(math.log(10))
print(math.log10(8))
print(math.ceil(2.8))
print(math.floor(5.8))

print(math.ceil(2.4))
print(round(2.4))
print(round(2.6))

# print(ceil(2,4)) error
print(round(2,4))
print(round(5.7890,2))'''

'''# difference between ceil, round and floor
a=5.8790
print(math.ceil(a))
print(math.floor(a))
print(round(a,2))
print(round(a,1))'''


'''# from keyword 
from math import pi, sqrt, log
print(pi, sqrt(4), log(10))'''

# System module

# import sys
# print(sys.path)
# for i in sys.path:
#     print(i)
# print(sys.version)

# OS Module
# OS --> it interacts with the system

'''import os
print(os.path)

# print(os.listdir())
# getcwd --> get current working directory
# print(os.getcwd())
# print(os.mkdir("NOV28"))
# print(os.listdir())

print(os.chdir("C:\\Users\\Usha Biratthi\\OneDrive\\Desktop"))
print(os.listdir())'''


# random Module --> To generate random number in python, "randint" function is used. 
# These function is defined in random module

# import random
'''
# sample
a=random.sample(range(10,20),5)
print(a)

# randint() --> includes last value also
a=random.randint(20,30)
print(a)

# choice()
a=[3,4,5,6,7,8,9]
b=random.choice(a)
print(b)'''



'''# task
# dice code

import random

while 1:
    n = int(input("Enter the number of dice: "))

    for i in range(1):
        b = random.randint(1, 6)
        print("The dice is:", b)

    option = input("Do you want to roll again? (yes/no): ").lower()

    if option != "yes":
        break
'''



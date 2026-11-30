# calendar

import calendar

'''year = 2004
month = 3
print(calendar.month(year, month))'''

'''year=2027
print(calendar.calendar(year))'''

'''year = int(input("Enter the year: "))
month = int(input("Enter the month: "))
print(calendar.month(year, month))'''

# date & time

'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''

# important for interview
'''# epoch time
import time
a=time.time()
print(a)

b=time.localtime(a)
print(b)

print(f"Today date is {b.tm_mday} - {b.tm_mon} - {b.tm_year}")
print()

print(f"Time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
print(f"day is:{b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''


# tasks
'''import random
import time
a=random.sample(range(10),10)
# print(a)
for i in a:
    print(i)
    time.sleep(2)'''

'''import random
import time
for i in range(10):
    a=random.randint(200,400)
    print(a)
    time.sleep(2)

import random
import time
for i in range(10):
    a=random.sample(range(100, 200),1)
    print(a)
    time.sleep(2)'''




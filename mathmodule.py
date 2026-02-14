#modules -math->math operations
import math
'''print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(pow(2,3))
print(math.tan(45))
print(math.log(2))
print(math.sin(30))
print(math.cos(60))
print(pi)#error
print(math.ceil(7.9))
print(math.floor(7.9))
print(math.ceil(5.5))
print(math.floor(5.5))
print(math.ceil(7,9))#error
print(math.floor(7,9))#erreor'''

#from keyword to import multiple modules from a module at a time
'''from math import sqrt,pow,tan,log
print(tan(45))
print(pow(2,3))
print(log(2))
print(math.pi)'''

#system module->system related paths and data
'''import sys
print(sys.path)#in compiler gives file path in interpreter gives the idle path
print(sys.version)
for i in sys.path:
    print(i)'''

#random module->to generate random numbers-ex-otp,numberws on dice in ludo game
'''def:to generate ramdom  number in python,randint() function is used,this function is defined in random module.
python defines a set of functions that are used to generate or manipulate random numbers through the random module.'''
#sample-> for multiple random values
'''import random
a=random.sample(range(10,40),21)
b=random.range(10,40),21)#error
print(a)'''


#randint()
'''import random
a=random.randint(3,10)#includes 10 also
print(a)'''

#choice
'''import random
a=[10,20,30,40,50]
b=random.choice(a)#only list is acceptable
print(b)'''

'''import random
a=random.sample(range(1,7),1)
print(a)'''


#task
'''take a input number as a representation of roilling dice then it should pass a number then give options if yes repeat the process else break'''
'''import random
while True:
    dice=int(input("Roll of dice:"))
    a=random.randint(1,6)
    print(a)
    ch=input(" choose an option (yes/no): ")
    if ch=="yes" or ch=="y":
        continue
    elif ch=="no" or  ch=="n":
        break
    else:
        print("invalid option")'''

import random
'''def repeat():
    dice=int(input("Roll of dice:"))
    a=random.randint(1,6)
    print(a)
    ch=input(" choose an option (yes/no): ")
    if ch=="yes" or ch=="y":
        repeat()
    elif ch=="no" or  ch=="n":
        pass
    else:
        print("invalid option")
repeat()'''
#print(random.random())
#ascii-american standard code information interchange-> to convert numbers and characters to characters and numbers to be understandable by system
#chr->accepts numbers and generate characters
'''print(chr(80))
print(chr(65))
print(chr(90))
print(chr(30))
print(chr(95))'''
#ord->accepts charaqcters and generates respective number
'''print(ord("a"))
print(ord("z"))'''

#task print(a-z and A-z) in a single line
'''for i in range(65,91):
    print(chr(i),end=" ")
print("\n")
for i in range(97,123):
    print(chr(i),end=" ")'''
            #(or)
'''for i in range(ord("A"),ord("Z")):
    print(chr(i),end=" ")
print("\n")
for i in range(ord("a"),ord("z")):
    print(chr(i),end=" ")'''

#task
'''print ascii for each letter in your name'''
'''n=input("enter your name:")
for i in n:
    print(i,"-",ord(i))'''


#calender
'''import calendar
year=2026
month=3
print(calendar.month(year,month))'''

'''import calendar
year=2027
print(calendar.calendar(year))'''

'''from calendar import calendar
print(calendar(2027))'''


#from calendar import month
'''import calendar
year=int(input("enter year:"))
month=int(input("enter month:"))
print(calendar.month(year,month))'''


#datetime
'''from datetime import date
a=date.today()
print(a)
'''
'''import datetime
a=datetime.datetime.now()
print(a)'''

#epoch time()
'''import time
a=time.time()
print(a)#epoch time
b=time.localtime(a)
print(b)
print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")
print(f"{b.tm_wday}-{b.tm_yday}-{b.tm_isdst}")'''


#otp
'''import random
import time
for i in range(10):
    print(random.randint(1000,9999))
    time.sleep(2)'''






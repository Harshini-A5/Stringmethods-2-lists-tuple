Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#string methods
#formatting
'''used to add additional information'''
'used to add additional information'
a=10
b=20
print(a+b)
30
print("the sum is",a+b)
the sum is 30
print("the sum is,a+b")
the sum is,a+b
city="mtm"
print("the city is:",city)
the city is: mtm
#format
'''adding additional data using {} and formatmethod'''
'adding additional data using {} and formatmethod'
a="motu
SyntaxError: unterminated string literal (detected at line 1)
a="motu"
b="patlu"
print("hello {}{}".format(a,b))
hello motupatlu
print("hello {} {}".format(a,b))
hello motu patlu
print("hello {} hello{}".format(a,b))
hello motu hellopatlu
print("hello {}hello {}".format(a,b))
hello motuhello patlu
print("hello {} hello {}".format(a,b))
hello motu hello patlu
c="how r u?"
print("hello {} {} .{}".format(a,b,c))
hello motu patlu .how r u?
#fstring
'''formatingstring-directly formating in the flowerbraces'''
'formatingstring-directly formating in the flowerbraces'
a="tom"
b="jerry"
print(f"hello {a}{b}")
hello tomjerry
print(f"hello {a} {b}")
hello tom jerry




>>> #task
>>> a=5
>>> b=6
>>> print("the product of {}{} is:
...       
SyntaxError: unterminated string literal (detected at line 1)
>>> c=a*b
...       
>>> print("the product of {},{} is:",format(a,b,c))
...       
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    print("the product of {},{} is:",format(a,b,c))
TypeError: format expected at most 2 arguments, got 3
>>> print("the product of {},{} is {}:",format(a,b,c))
...       
Traceback (most recent call last):
  File "<pyshell#39>", line 1, in <module>
    print("the product of {},{} is {}:",format(a,b,c))
TypeError: format expected at most 2 arguments, got 3
>>> print("the product of {},{} is {}:".format(a,b,c))
...       
the product of 5,6 is 30:
>>> print(f"the product of {a},{b} is:{c}")
...       
the product of 5,6 is:30
>>> ''' print the multiplication of 2 numbers using format and fstring'''
...       
' print the multiplication of 2 numbers using format and fstring'
>>> print("the product of {},{} is:{}".format(a,b,c))
...       
the product of 5,6 is:30
>>> print(f"the product of {a},{b} is:{c}")
...       
the product of 5,6 is:30
>>> print(f"the product of {a},{b} is:{a}*{b}")
...       
the product of 5,6 is:5*6
>>> print(f"the product of {a},{b} is:{a*b}")
...       
the product of 5,6 is:30
>>> print("the product of {},{} is:{}".format(a,b,(a*b)))
...       
the product of 5,6 is:30
>>> #with and without a 3rd variable
...       

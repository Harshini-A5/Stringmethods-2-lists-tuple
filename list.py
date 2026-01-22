Python 3.12.8 (tags/v3.12.8:2dc476b, Dec  3 2024, 19:30:04) [MSC v.1942 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#list
'''used to store various values of various datatypes'''
'used to store various values of various datatypes'
a=[2,2.4,"python",(7+9j),True,False]
a
[2, 2.4, 'python', (7+9j), True, False]
type(a)
<class 'list'>
b=5.6
type(b)
<class 'float'>
c=[5.6]
type(b)
<class 'float'>
type(c)
<class 'list'>
# listmethods
a=["c","java","python"]
a
['c', 'java', 'python']
a.append("c++")
a
['c', 'java', 'python', 'c++']
a.append("ai","ml")
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.append("ai","ml")
TypeError: list.append() takes exactly one argument (2 given)
a.append(["ai","ml"])
a
['c', 'java', 'python', 'c++', ['ai', 'ml']]
#append is used to add only value directly to the list or a seperate list can be added
#extend
'''used to add multiple values but should be in a list'''
'used to add multiple values but should be in a list'
a.extend("ai","ml")
Traceback (most recent call last):
  File "<pyshell#21>", line 1, in <module>
    a.extend("ai","ml")
TypeError: list.extend() takes exactly one argument (2 given)
a.extend(["ai","ml"])
a
['c', 'java', 'python', 'c++', ['ai', 'ml'], 'ai', 'ml']
a=["c","java","python"]
a.extend(["ai","ml"])
a
['c', 'java', 'python', 'ai', 'ml']
a.extend("core")
a
['c', 'java', 'python', 'ai', 'ml', 'c', 'o', 'r', 'e']
a.extend(["core"])
a
['c', 'java', 'python', 'ai', 'ml', 'c', 'o', 'r', 'e', 'core']

#insert
'''used to insert vales at a particular position in a list unlike add values at the end like append and extend'''
'used to insert vales at a particular position in a list unlike add values at the end like append and extend'
a=["ds","python","c"]
a
['ds', 'python', 'c']
a.insert(1,"c++")
a
['ds', 'c++', 'python', 'c']
a.insert(1,"ai",2,"ml")
Traceback (most recent call last):
  File "<pyshell#38>", line 1, in <module>
    a.insert(1,"ai",2,"ml")
TypeError: insert expected 2 arguments, got 4
a.insert(2,"ai")
a
['ds', 'c++', 'ai', 'python', 'c']
a.insert(4,"ml")
a
['ds', 'c++', 'ai', 'python', 'ml', 'c']
a.insert(0,"java")
a
['java', 'ds', 'c++', 'ai', 'python', 'ml', 'c']

#index
'''used to find index values for values in the list'''
'used to find index values for values in the list'
a=['java', 'ds', 'c++', 'ai', 'python', 'ml', 'c']
a.index("c++")
2
#sort
'''used to sort the values in the list'''
'used to sort the values in the list'
a=['java', 'ds', 'c++', 'ai', 'python', 'ml', 'c']
a.sort()
a
['ai', 'c', 'c++', 'ds', 'java', 'ml', 'python']
a=[8,9,6,3,1,10]
a.sort()
a
[1, 3, 6, 8, 9, 10]

#reverse
'''used to print the reversed list'''
'used to print the reversed list'
\
a=["hi","hello","how","are","you"]
a.reverse()
a
['you', 'are', 'how', 'hello', 'hi']
a.sort
<built-in method sort of list object at 0x0000026AFD0EAAC0>
a.sort()
a
['are', 'hello', 'hi', 'how', 'you']
a=[0,1,2,3,4,5,6,7,89]
a.reverse()
a
[89, 7, 6, 5, 4, 3, 2, 1, 0]
a.sort()
a
[0, 1, 2, 3, 4, 5, 6, 7, 89]

#pop()
'''delete the last value completely or the mentioned of index value'''
'delete the last value completely or the mentioned of index value'
a=["java","c","python","ds"]
a.pop()
'ds'
a
['java', 'c', 'python']
a.pop(3)
Traceback (most recent call last):
  File "<pyshell#79>", line 1, in <module>
    a.pop(3)
IndexError: pop index out of range
a.pop(1)
'c'
a
['java', 'python']
a.pop("java")
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    a.pop("java")
TypeError: 'str' object cannot be interpreted as an integer

#remove
'''removes value by a directly giving value from the list instead of index'''
'removes value by a directly giving value from the list instead of index'
a=["hi","hello","how","are","you"]
a.remove("hello")
a
['hi', 'how', 'are', 'you']
a.remove(2)
Traceback (most recent call last):
  File "<pyshell#89>", line 1, in <module>
    a.remove(2)
ValueError: list.remove(x): x not in list

#copy
a=["hi","hello","how","are","you"]
a.copy()
['hi', 'hello', 'how', 'are', 'you']
b=a.copy()
a
['hi', 'hello', 'how', 'are', 'you']
b
['hi', 'hello', 'how', 'are', 'you']

#clear
a=["hi","hello","how","are","you"]
a.clear()
a
[]
a.append("hello")
a
['hello']

#count()
a=["hi","hello","how","are","you"]
a.count()
Traceback (most recent call last):
  File "<pyshell#107>", line 1, in <module>
    a.count()
TypeError: list.count() takes exactly one argument (0 given)
count(a)
Traceback (most recent call last):
  File "<pyshell#108>", line 1, in <module>
    count(a)
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("h")
0
a=["hi","hello","how","are","you","hi","hi"]
a.count("hi")
3

#len
>>> a=["hi","hello","how","are","you"]
>>> len(a)
5
>>> b="css"
>>> len(b)
3
>>> d=["css"]
>>> len(d)
1
>>> len("hello)
...     
SyntaxError: unterminated string literal (detected at line 1)
>>> len("hello")
...     
5
>>> len(["hello"])
...     
1
>>> a.count(["hi"])
...     
0
>>> a=["hi","hello","how","are","you"]
...     
>>> a.append(["hi"])
...     
>>> a
...     
['hi', 'hello', 'how', 'are', 'you', ['hi']]
>>> a.count(["hi"])
...     
1
>>> a.count("hi")
...     
1
>>> 
>>> 
>>> 
>>> ''' list is mutable-can change'''
...     
' list is mutable-can change'
>>> len("world
...     
SyntaxError: unterminated string literal (detected at line 1)
>>> len("world")
...     
5

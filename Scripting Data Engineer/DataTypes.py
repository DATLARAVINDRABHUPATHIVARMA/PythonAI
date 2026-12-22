name = "raja"
name
'raja'
type(name)
# <class 'str'>
name = input("Enter Name: ")
# Enter Name: Raju
name
'Raju'
num=67
type(num)
# <class 'int'>
num = int(input("enter value"))
# enter value56
num
56
name= "Sruthi Yuvarani"
name[0]
'S'
name[3::2]
'tiYvrn'
name[-1::-1]
'inaravuY ihturS'
print(name)
# Sruthi Yuvarani

a= True
type(A)
Traceback (most recent call last):
#   File "<pyshell#16>", line 1, in <module>
#     type(A)
# NameError: name 'A' is not defined. Did you mean: 'a'?
# type(a)
# <class 'bool'>
a=70<40
a
False
a=None
type(a)
# <class 'NoneType'>
f=45.68896
type(f)
# <class 'float'>
# a=5+6a
# SyntaxError: invalid decimal literal
z=7+5j
z
(7+5j)
z.real
7.0
z.imag
5.0
z.conjugate
# <built-in method conjugate of complex object at 0x0000019D922B6030>
z.from_number
# <built-in method from_number of type object at 0x00007FF92C24B120>
type(z)
# <class 'complex'>

list
# <class 'list'>
li=[56,67,89,90,34]
type(li)
# <class 'list'>
t=("rat",56,"op",58)
t
('rat', 56, 'op', 58)
type(t)
# <class 'tuple'>
range(10)
range(0, 10)


# Tuple, List, set, Dictionary are the data types which can hold multiple values.
t=(56,78,90,36,48)
t
(56, 78, 90, 36, 48)
type(t)
# <class 'tuple'>
# a = bytes(['a','b','c'])
# Traceback (most recent call last):
#   File "<pyshell#3>", line 1, in <module>
#     a = bytes(['a','b','c'])
# TypeError: 'str' object cannot be interpreted as an integer
a= bytes([65,66,67])
a
b'ABC'
s={1,4,60,67,43,78}
s
{1, 67, 4, 43, 60, 78}
s
{1, 67, 4, 43, 60, 78}
s
{1, 67, 4, 43, 60, 78}
s.append(6)
# Traceback (most recent call last):
#   File "<pyshell#10>", line 1, in <module>
#     s.append(6)
# AttributeError: 'set' object has no attribute 'append'
# s.add(56)
# s
# {1, 67, 4, 56, 43, 60, 78}
s
{1, 67, 4, 56, 43, 60, 78}
s.pop()
1

s
{67, 4, 56, 43, 60, 78}
s.pop()
67

s
{4, 56, 43, 60, 78}
x=frozenset(s)
x
frozenset({4, 56, 43, 60, 78})
type(x)
# <class 'frozenset'>
dic = {"jemi":5,"shrey":31,"capsey":64}
dic.values()
# dict_values([5, 31, 64])
# dic.keys()
# dict_keys(['jemi', 'shrey', 'capsey'])
# dic[1][0][0]
# Traceback (most recent call last):
#   File "<pyshell#26>", line 1, in <module>
#     dic[1][0][0]
# KeyError: 1
# dic[0]
# Traceback (most recent call last):
#   File "<pyshell#27>", line 1, in <module>
#     dic[0]
# KeyError: 0
# dic["jemi"]
# 5
# dic.items()
# dict_items([('jemi', 5), ('shrey', 31), ('capsey', 64)])
# dic[120]
# Traceback (most recent call last):
#   File "<pyshell#30>", line 1, in <module>
#     dic[120]
# KeyError: 120
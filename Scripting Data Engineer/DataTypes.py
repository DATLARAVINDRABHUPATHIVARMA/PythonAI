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
Python 3.14.8 (tags/v3.14.8:8e6e75d, Sep 30 2026, 18:19:33) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
print(3+8)
11
a=10
print(a)
10
b=6
print(b)
6
c=11
print(C)
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    print(C)
NameError: name 'C' is not defined. Did you mean: 'c'?
print(c)
11
a4=8
print(a4)
8
a0123456789=1000
print(a0123456789)
1000
name="chandu"
print(name)
chandu
country="India"
print(country)
India
print("chandu")
chandu
#do not start keyword as a variable
if=3
SyntaxError: invalid syntax
elif=6
SyntaxError: invalid syntax
else=8
SyntaxError: invalid syntax
@=50
SyntaxError: invalid syntax
 a=9
 
IndentationError: unexpected indent
_a=46
print(-a)
-10
print(_a)
46
#donot give space bw 2 words
first name="chandana"
SyntaxError: invalid syntax
first_name="chandana"
print(first_name)
chandana
fname="chandana"
lname="B"
print(fname+lname)
chandanaB
print(fname+" "+lname)
chandana B
>>> print(fname+"."+lname)
chandana.B
>>> a,b=2,3
>>> print(a,b)
2 3
>>> print(a+b)
5
>>> a=3,b=6
SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?
>>> a=3;b=6
>>> print(a,b)
3 6
>>> print(a+b)
9
>>> a,b,c,d=1,2,3,4
>>> print(a,b,c,d)
1 2 3 4
>>> a,b,c=1,2,5,4,8,7,9
Traceback (most recent call last):
  File "<pyshell#45>", line 1, in <module>
    a,b,c=1,2,5,4,8,7,9
ValueError: too many values to unpack (expected 3, got 7)
>>> a=2,6,8,4,7,9
>>> print(a)
(2, 6, 8, 4, 7, 9)
>>> a,b,c=10
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a,b,c=10
TypeError: cannot unpack non-iterable int object
>>> a=b=c=10
>>> print(a,b,c)
10 10 10
>>> a,b,c=(2,7,9)
>>> print(a,b,c)
2 7 9
>>> age=18
>>> print(age)
18
>>> Age=18
>>> print(Age)
18
>>> AGE=18
>>> print(AGE)
18
a=6
print(a)
6
del a
print(a)
#we get an error


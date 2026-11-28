Python 3.14.8 (tags/v3.14.8:8e6e75d, Sep 30 2026, 18:19:33) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatypes
a=4
type(a)
<class 'int'>
b=2.7
type(b)
<class 'float'>
c="python"
type(c)
<class 'str'>
d=3+2j
type(d)
<class 'complex'>
# in complex only  j is allowed
e=4+2i
SyntaxError: invalid decimal literal
f=4-5j
type(f)
<class 'complex'>
y=true
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    y=true
NameError: name 'true' is not defined. Did you mean: 'True'?
y=True
type(y)
<class 'bool'>
z=False
type(z)
<class 'bool'>
#int,float,str,complex,bool
#datatypes conversions
int(6)
6
int(6.9)
6
int(code)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    int(code)
NameError: name 'code' is not defined. Did you forget to import 'code'?
int("code")
Traceback (most recent call last):
  File "<pyshell#23>", line 1, in <module>
    int("code")
ValueError: invalid literal for int() with base 10: 'code'
int(4+7j)
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    int(4+7j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
float(8)
8.0
float(8.4)
8.4
float("hi")
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    float("hi")
ValueError: could not convert string to float: 'hi'
float(3+5j)
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    float(3+5j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
>>> float
<class 'float'>
>>> float(False)
0.0
>>> #str
>>> str(7)
'7'
>>> str(4.6)
'4.6'
>>> str("chandu")
'chandu'
>>> str(True)
'True'
>>> #complex
>>> complex(3)
(3+0j)
>>> complex(4.3)
(4.3+0j)
>>> complex("hi")
Traceback (most recent call last):
  File "<pyshell#49>", line 1, in <module>
    complex("hi")
ValueError: complex() arg is a malformed string
>>> complex(5+6j)
(5+6j)
>>> complex(False)
0j
>>> complex(True)
(1+0j)
>>> #bool
>>> bool(1)
True
>>> bool(7)
True
>>> bool(0)
False
>>> bool(7.5)
True
>>> bool("python")
True
>>> bool(3+4j)
True
>>> bool(False)
False
>>> bool(True)
True

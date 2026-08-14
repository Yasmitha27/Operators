Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #arthematic
>>> a=4
>>> b=6
>>> print(a+b)
10
>>> print(a-b)
-2
>>> print(a*b)
24
>>> print(a//b)
0
>>> print(a/b)
0.6666666666666666
>>> print(a%b)
4
>>> print(a**b)
4096
>>> #assignment
>>> a=2
>>> b=5
>>> a+=b
>>> a
7
>>> a
7
>>> a-=1
>>> a
6
>>> a*=3
>>> a
18
>>> a//=2
>>> a
9
>>> a/=5
>>> a
1.8
>>> a%=7
>>> a
1.8
a**4
10.4976
b+=a
b
6.8
b-=2
b
4.8
b*=9
b
43.199999999999996
b//=2
b
21.0
b/=7
b
3.0
b%=1
b
0.0
b**6
0.0
#comparision
a=3
b=9
a<b
True
a>b
False
b>a
True
b<a
False
a!=b
True
a==b
False
a<=b
True
b>=a
True
#logical
a=5
b=9
a<b and b
9
a<b and b>a
True
a<=b and b<=a
False
a<=b and b>=a
True
a!=b and a==b
False
a=9
b=12
a<b or b>a
True
a<=b or b>=a
True
a!=b or a==b
True
not True
False
not False
True
#identify
a=3
type(a) is int
True
type(a) is not int
False
a=8.9
if type(a) is not int
SyntaxError: expected ':'
type(a) is not int
True
#membership
a=3,4,5,6,7,8,9
9 in a
True
10 in a
False
10 not in a
True
#bitwise
a=2
b=4
a&b
0
a=3
b=6
a&b
2
bin(10)
'0b1010'
bin(6)
'0b110'
a=6
b=7
a|b
7
a=4
b=5
a|b
5
a=6
not 6
False
a=8
b=9
a^b
1
a=3
b=7
a^b
4
a=5
a<<2
20
\
  a=6
SyntaxError: unexpected indent
a=6
a>>7
0

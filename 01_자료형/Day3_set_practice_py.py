Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# 집합 자료형 만들기#
s1 = set([1,2,3])
s1
{1, 2, 3}

#문자열
3
s2 = set("Hello")
s2
{'H', 'e', 'o', 'l'}

#교집합 구하기#
s1 = set([1,2,3,4,5,6])
s2 = set([4,5,6,7,8,9])
print(s1)
print(s2)

SyntaxError: multiple statements found while compiling a single statement
s1 = set([1,2,3,4,5,6])
s2 = set([4,5,6,7,8,9])

SyntaxError: multiple statements found while compiling a single statement
s1 = set([1,2,3,4,5,6])
s2 = set([4,5,6,7,8,9])

s1 & s2
{4, 5, 6}
>>> 
>>> #합집합 구하기#
>>> s1.union(s2)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
>>> 
>>> #차집합 구하기#
>>> s1 - s2
{1, 2, 3}
>>> 
>>> s1/difference(s2)
Traceback (most recent call last):
  File "<pyshell#22>", line 1, in <module>
    s1/difference(s2)
NameError: name 'difference' is not defined
>>> s1.difference(s2)
{1, 2, 3}
>>> 
>>> #값 1개 추가하기 - add #
>>> s1 = set([1,2,3])
>>> s1.add(4)
>>> s1
{1, 2, 3, 4}
>>> 
>>> #값 여러개 추가하기 - update#
>>> s1. set([1,2,3])
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    s1. set([1,2,3])
AttributeError: 'set' object has no attribute 'set'
>>> s1 = set([1,2,3])
>>> s1.update([4,5,6])
>>> s1
{1, 2, 3, 4, 5, 6}
>>> 
>>> #특정 값 제거 - remove#
>>> s1 = set([1,2,3])
>>> s1.remove(2)
>>> s1
{1, 3}

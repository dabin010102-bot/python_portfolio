Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#되새김 문제#
a = (80 + 75 + 55)/3
print("홍길동 씨의 과목별 점수 :" ,a)
홍길동 씨의 과목별 점수 : 70.0

if 13 % 2 = 0 :
    
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
if 13 % 2 == 0 :
    print("짝수입니다")
else :
    print("홀수입니다")
end if
SyntaxError: invalid syntax
if 13 % 2 == 0 :
    print("짝수입니다")
else :
    print("홀수입니다")
13
SyntaxError: invalid syntax
if a % 2 == 0 :
    print("짝수입니다")
else :
    print("홀수입니다")

    
짝수입니다

>>> pin = "881120-1068234"
>>> yyyymmdd = pin[:6]
>>> num = pin[7:14]
>>> print(yyyymmdd)
881120
>>> print(num)
1068234
>>> 
>>> pin = "881120-1068234"
>>> pin[7]
'1'
>>> a = "a:b:c:d"
>>> b = a.replace(":","#")
>>> print(b)
a#b#c#d
>>> 
>>> a= [1,3,5,4,2]
>>> a.reverse()
>>> a.sort()
>>> print(a)
[1, 2, 3, 4, 5]
>>> a = ['life','is','too','short']
>>> result = a.join()
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    result = a.join()
AttributeError: 'list' object has no attribute 'join'
>>> result = " ".join(a)
>>> print(result)
life is too short
>>> 
>>> a = (1,2,3)
>>> a = a + (4,)
>>> print(a)
(1, 2, 3, 4)
>>> 
>>> a = dict()
>>> a
{}

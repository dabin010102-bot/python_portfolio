Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
# 딕셔너리 쌍 추가
a = {1: 'a'}
a[2] = 'b'
print(a)  # {1: 'a', 2: 'b'}

a['name'] = 'pey'
print(a)  # {1: 'a', 2: 'b', 'name': 'pey'}

a[3] = [1, 2, 3]
print(a)  # {1: 'a', 2: 'b', 'name': 'pey', 3: [1, 2, 3]}

# 딕셔너리 요소 삭제 (키로 삭제)
del a[1]
print(a)  # {2: 'b', 'name': 'pey', 3: [1, 2, 3]}

# key를 사용해서 value 열기
grade = {'pey': 10, 'juliet': 99}
print(grade['pey'])     # 10
print(grade['juliet'])  # 99

# 주의: 같은 key가 여러 번 쓰이면 마지막에 지정한 값으로 '덮어씀'
a = {1: 'a', 1: 'b'}
print(a)  # {1: 'b'}

# key 리스트 / value 리스트 얻기
a = {'name': 'pey', 'phone': '010-9999-1234', 'birth': '1118'}
print(a.keys())        # dict_keys([...])
print(list(a.keys()))  # ['name', 'phone', 'birth']
print(a.values())      # dict_values([...])
print(list(a.values()))# ['pey', '010-9999-1234', '1118']

# (추가) key-value 쌍 보기
print(a.items())       # dict_items([...])
print(list(a.items())) # [('name','pey'), ('phone','010-9999-1234'), ('birth','1118')]

# 안전하게 value 얻기: get (키 없을 때 None 대신 기본값 주기)
print(a.get('address'))           # None
print(a.get('address', '없음'))   # '없음'

#key로 value 얻기- get #
a = {'name': 'pey', 'phone': '010-9999-1234', 'birth': '1118'}
a.get('name')

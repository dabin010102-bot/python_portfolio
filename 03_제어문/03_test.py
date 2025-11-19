result = 0
i = 1
while i <= 1000 :
    if i & 3 == 0 :
        result += 1 # 맞는것만하는거임
    i += 1 #이건 맞더라도 하는거니까 else를 안붙힘

print(result)

a = 0
while True :
    a += 1
    if a > 5 : 
        break
    print('*' *a)

for b in range(1,101) : 
    print(b)

A = [70,60,55,75,95,90,80,80,85,100]
total = 0
for score in A:
    total += score
average = total/len(A)
print(average)
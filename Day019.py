a = input('Enter a string : ')
m = ''
n = len(a)
for i in range(n):
    seen = set()
    for j in range(i,n):
        if a[j] in seen:
            break
        seen.add(a[j])
    else:
        j = n
    if len(m) < len(a[i:j]):
        m = a[i:j]
    if j == n:
        break
print(m)

# Another approach

a = input('Enter a string : ')
m = ''
n = len(a)
i = 0
j = 0
d = {}

while j < len(a):
    if a[j] in a[i:j]:
        if len(m) < len(a[i:j]):
            m = a[i:j]
            i = d[a[j]] + 1
    d[a[j]] = j
    j += 1
    
if len(m) < len(a[i:j]):
    m = a[i:j]
print(m)

# for i in range(n):
#     seen = set()
#     for j in range(i,n):
#         if a[j] not in seen:
#             seen.add(a[j])
#             print(seen)
        # else:
        #     j = n
            
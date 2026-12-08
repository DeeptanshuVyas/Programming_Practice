n = int(input('Enter a number : '))

i = 1
product = 0

# for i in range(i,n):
#     if n%i == 0:
#         product = product + i
#     i += 1
    
# if product == n:
#     print('Perfect number')
# else:
#     print('Not a perfect number')

while i<n:
    if n%i == 0:
        product += i
    i += 1
    
print('perfect' if product == n else 'not perfect')

def perfect(n):
    res = 0
    for i in range(1,n):
        if n%i == 0:
            res += 1
    return res == n

print(perfect(28))
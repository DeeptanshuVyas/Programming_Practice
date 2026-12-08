# n = int(input('Enter a number : '))
# # i = 0
# for i in range(n):
#     print('', end= ' ')
#     # for j in range(n):
#     #     print('*', end = ' ')
#     for i in range(n-i):
#         print('',end = ' ')
#     for i in range(n-i):
#         print('*',end = ' ')


        
#     print()
    
    
# print('=====')

# for i in range(1,n+1):
#     # print((i*2)-1, end = ' \n')
#     for j in range(n-i):
#         print(' ',end = ' ')
#     for j in range((i*2)-1):
#         print('*', end = ' ')
#     print()
    
    
print('=====')

n = 5
i = 0
# Print a square
for i in range(1,n+1):
    # print('*', end = ' ')
    for i in range(1,n+1):
        print('*', end = ' ')
    print()
    
print('=====')
n = 9
for i in range(1,n+1):
    # print('*', end = '')
    for j in range(1,n+1):
        # print((n-j+1),end = '')
        if i == j or i == n or i == 1 or i+j ==(n+1) or j == 1 or j == n :
            print('*',end = ' ')
        else:
            print(' ', end = ' ')
        
    print()
    
print('=====')
    
for i in range(1, n+1):
    for j in range(1,n+1):
        if (i in (1,n) or
            j in (1,n) or
            i == j or
            i == n-j+1):
            print('*', end = ' ')
        else:
            print(' ', end = ' ')
    print()
    
    
print('CHESS')
b = '◾'
w = '◽'

n = 8
for i in range(n):
    for j in range(n):
        if (i+j) % 2  == 0:
            print(w , end = '')
        else:
            print(b , end = '')
    print()
# for i in range(1,5):
#     print('* ' * i)
   
# for i in range(1,5):
#     for j in range(i):
#         print(i,'', end = '')
#         i+=1
#     print()
    
# print('=====')

# n = int(input('Enter a number :'))

# for i in range(0,n+1):
#     for j in range(i):
#         print(' ',end=' ')
#     for j in range(n-i):
#         print('*',end = ' ')
#     print()
    
# print('=====')
# # n = 5
# for i in range(0,n+1):
#     for j in range(n-i):
#         print(' ',end='')
#     for j in range(i):
#         print('*',end = ' ')
#     print()


n = int(input('Enter a number: '))
for i in range(1,n+1):
    for j in range(n-i):
        print(i,end = '')
        print(end='')
    # for j in range(n):
    #     print('')
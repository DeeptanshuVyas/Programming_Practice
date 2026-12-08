a = int(input('Enter a number'))

# prime = True
# for i in range(1,a):
#     if a%1 == 0 and a%a == 0:
#         print('Prime')
# else:
#     print('Not Prime')
    
    
# for i in range(2,a):
#     if a%i == 0:
#         prime = False
#         break

# print(prime)

if a > 1:
    prime = True
    for i in range(2,a):
        if a%i == 0:
            prime = False
    if prime:
        print('Prime')
    else:
        print('Not a prime number')
else:
    print('Number is leaa than 1')

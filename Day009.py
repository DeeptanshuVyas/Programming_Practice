# # Triangle program

# # a = int(input('Enter 1st number'))
# # b = int(input('Enter 2nd number'))
# # c = int(input('Enter 3rd number'))

# # if a<0 or b<0 or c<0:
# #     print('Length can not be negative')
# # elif (a+b) > c and (a+c) > b and (b+c) > a:
# #     print('It is a triangle')
# #     if a == b == c:
# #         print('Equilateral Triangle')
# #     elif a == b or b == c or c == a:
# #         print('Isoscales')
# #     else:
# #         print('Scalen')
# # else:
# #     print('Can-not form a trinagle')
    
# # WAP to validate a given date
# date = int(input('Enter date'))
# month = int(input('Enter month'))
# year = int(input('Enter year'))

# month1 = [1,3,5,7,8,10,12]
# month2 = [3,6,9,11]

# if (year%4 == 0 and year%100 == 0) or year%400 == 0:
#     if month == 2:
#         if 0 < date <= 30:
#             print('It is valid date')
#     if month in month1:
#         if 0 < date <= 31:
#             print('It is valid')
#     print('Valid date')
# else:
#     print('Not a valid date')


## Way -- 2

# day=int(input('enter a day'))
# month=int(input('enter a month'))
# year=int(input('enter a year'))

# # def check_date(day,month,year):
m1=[1,3,5,7,8,10,12]
m2=[4,6,9,11]
# if day<=0 or month <=0 or year <=0:
#     print('its not a vailid date')
# elif day == 29 :
#     if month == 2 :
#         if (year%4==0 and year%100!=0) or year%400==0 :
#             print('valid & Leap year')
#         else :
#             print('given year is not a leap year, invalid date ,  ')
#     else :
#         if month <13:
#             print('valid date')
#         else :
#             print('not valid date')
# elif day<31 and month in m2 :
#     print('valiid date')
# elif day<32 and month in m1:
#     print('valid date')
# elif day<29 and month==2 :
#     print('valid')
# else :
#     print('not valid')
    
    
# print(check_date(28,2,2026))



# Way -- 3

day=int(input('enter a day'))
month=int(input('enter a month'))
year=int(input('enter a year'))
def valid_date(day, end):
    if 0 < day <= end:
        return 'Valid'
    return 'Invalid'


if year > 0:
    if month == 2:
        if (year%4==0 and year%100!=0) or year%400==0 :
            print(valid_date(day, 29))
        else:
            print(valid_date(day, 28))
    elif month in m1:
        print(valid_date(day, 31))
    elif month in m2:
        print(valid_date(day,30))
    else:
        print('Invalid')
else:
    print('Invalid')
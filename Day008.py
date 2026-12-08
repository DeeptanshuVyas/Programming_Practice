# Matrix
a = eval(input('Enter first list'))
b = eval(input('Enter second list'))


def same_valid(m1,m2):
    if len(m1) == len(m2) and len(m1) > 0:
        l = len(m1[0])
        for i in range(len(m1)):
            if not len(m1[i]) == l and len(m2[i] == l):
                return False
            return True
        else:
            return False
        
print(same_valid(a,b))

if same_valid(a,b):
    res = []
    for i in range(len(a)):
        res.append([])
        for j in range(len(a[0])):
            res[i].append(a[i][j] + b[i][j])
else:
    print('Cannot add coz they are not same')

print(res)
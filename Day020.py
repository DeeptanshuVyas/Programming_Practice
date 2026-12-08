# # WAP to find the longest non-repeating values(collection) in a list
# Find all the pairs whose sum is equal to the target

# a = [1,2,3,4,1,2,3,4,5,6,7,8,9]

# i = 0
# j = 0
# seen = {}
# l = []

# for i in a:
#     if a[i] in seen and seen[a[i]] > i:
#         i = seen[a[i]] + 1
#         print(l)




# a = [1,2,3,4,1,2,3,4,5,6,7,8,9]
# m = ''
# n = len(a)
# i = 0
# j = 0
# d = {}

# while j < len(a):
#     if a[j] in a[i:j]:
#         if len(m) < len(a[i:j]):
#             m = a[i:j]
#             i = d[a[j]] + 1
#     d[a[j]] = j
#     j += 1
    
# if len(m) < len(a[i:j]):
#     m = a[i:j]

# print(m)




nums = [1,2,8,6,9,4,3]
t = 9

# i = 0
# j = -1
op = []

# nums[i] = 0
# nums[j] = -1
# sum = nums[i]+nums[j]

# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         if (nums[i]+nums[j]) == t:
#             op.append((nums[i],nums[j]))
# print(op)
print('=====')
seen = set()

for i in range(len(nums)):
    if t-nums[i] in seen:
        op.append((t-nums[i],nums[i]))
    seen.add(nums[i])
    
print(op) 
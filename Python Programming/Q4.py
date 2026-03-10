# 4. Find elements present in first list but not in second using set

list1 = [1, 2, 3, 4]
list2 = [3, 4, 5]

result = set(list1) - set(list2)
print(result)
# 7. Find symmetric difference between two sets without built-in methods

set1 = {1, 2, 3}
set2 = {3, 4, 5}

result = (set1 - set2) | (set2 - set1)
print(result)
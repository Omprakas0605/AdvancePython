# 8. Remove common characters from two strings using set

s1 = "hello"
s2 = "world"
common = set(s1) & set(s2)
new_s1 = "".join([c for c in s1 if c not in common])
new_s2 = "".join([c for c in s2 if c not in common])
print(new_s1)
print(new_s2)
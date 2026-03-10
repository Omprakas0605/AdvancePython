# 5. Check if all characters in a string are unique using set

s = "python"

if len(s) == len(set(s)):
    print("All characters are unique")
else:
    print("Characters are not unique")
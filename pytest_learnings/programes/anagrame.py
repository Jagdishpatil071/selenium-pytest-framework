"""2. Check if two strings are anagrams

Input: "listen", "silent"
Output: True"""

def check_string_are_anagrame(string_1: str, string_2: str):
    """Checking two string are anagrame"""

    if len(string_1) != len(string_2):
        return False
    else:
        print(f"{string_1} and {string_2} both are anagrame during first check")


    lst = list(string_1)


    for char in string_2:
        if char in lst:
            lst.remove(char)
        else:
            return False
        
    return len(lst) == 0 


check_string_are_anagrame(string_1="jagdish", string_2= "jagdish")
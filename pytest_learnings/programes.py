# def reverse_string(name: str) -> str:
#     """Reversed the given string"""

#     rev = ""
#     for char in name:
#         rev = char + rev
#     print("Reversed string is :", rev)


# def count_ovals(sttr: str):
#     """Count ovals from string"""

#     oval_lst = ["a", "e", "i", "o", "u"]
#     count = 0

#     sttr = sttr.lower()

#     for char in sttr:
#         if char in oval_lst:
#             count+=1
#     print("Number of ovals are :", count)

# def differance_between_two_list(lst1: list, list2: list):
#     """Differance between two list"""

#     list3 = []

#     for num in lst1:
#         if num in list2:
#             list3.append(num)
#     print("common elemets are:", list3)


# def extract_number_from_string(strr: str):
#     """Extract number from string"""

#     extract_num = []

#     for char in strr:
#         if char.isdigit():
#             extract_num.append(char)
#     print("Extracted number from string is:", extract_num)

# def remove_duplicates_from_list(lst:list):
#     """Remove Duplicates from list"""

#     new_lst =[]

#     for num in lst:
#         if num not in new_lst:
#             new_lst.append(num)
#     print("List after removing dupliocates :", new_lst)


# def non_repetetive_char_frm_str(strr: str):
#     """Finding non repetetive character from string"""
#     non_rep_char = []
#     for char in strr:
#         if char not in non_rep_char:
#             non_rep_char.append(char)
#     print("Non repetetive characters are:", non_rep_char)

# def find_largest_num(lst: list):
#     """Find largest number from the list"""

#     largest_num = lst[0]

#     for num in lst:
#         if num > largest_num:
#             largest_num = num
#     print(largest_num)

# total = 0
# for n in [1,2,3,4,5]:
#     total += n
#     print(total)


# find_largest_num(lst=[1,22,4,15,10])
# # reverse_string("Amazon Automation")
# # count_ovals("jAgdish")
# # differance_between_two_list(lst1=[1,2,3,4,5], list2=[1,2,6,7,8])
# # extract_number_from_string(strr = "jagd12pati")
# remove_duplicates_from_list(lst=[1,2,2,3,4,5,6,5])
# non_repetetive_char_frm_str(strr="jagdishaasss")


string = "Amazon Automation"
rev = ""
ts = " "

for char in string:
    if char == ts:
        rev = char +rev
        print("Reversed string is:", rev)
        break
        


# for char in string:
#     rev = char + rev 
# print("Reversed string is:", rev)

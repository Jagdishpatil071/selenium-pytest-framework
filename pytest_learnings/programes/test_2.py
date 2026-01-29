def reversed_string(string: str):
    """Programe for reversed the string"""
    rev = ""
    for char in string:
        rev = char+ rev

    print("Reversed string is:", rev)

def reversed_the_list(lst: list):
    """Programe for the reversed the list"""

    rev_lst = []

    for num in lst:
        rev_lst = [num] + rev_lst
    print("Reverse list is:", rev_lst)



def check_palidrome(lst: list):
    """Check number is palidrome"""

    left = lst[0]
    right = len(lst)-1
    print("last index is:", right)



    while left > right:
        print ("Number was not palidrome in intial check")
    if lst[left] != lst[right]:
        print("Number is not palidrome")
        left += 1 
        right -1

    else:
        print("Numbers are palidrome")

def find_non_repeteive_char(string: str):
    """Find non repetetive chars"""
    non_repetetive = []

    for char in string:
        if string.count(char) ==1 :
            non_repetetive.append(char)

    print("Non Repetetive characyrers are:", non_repetetive)


def remove_duplicates(lst1: list, lst2: list):
    """Remove duplicates from lists"""
    duplicates_value = []

    for item in lst1:
        if item in lst2:
            duplicates_value.append(item)

    print("Duplicate iteams ate:", duplicates_value)




def find_maximun_minimun(nums: list):
    """Find the maximum and minimun number from the list"""
    min = nums[0]
    max = nums[0]

    for num in nums:
        if num > max:
            max = num 
        if num < min:
            min = num
    print("Maximum number is:", max)
    print("Minimun number is:", min)



# find_maximun_minimun(nums=[1,20,50,40,300])
# remove_duplicates(lst1=[1,2,3,4], lst2=[4,5,6])
# find_non_repeteive_char(string="JagdishPatil" )
# check_palidrome(lst=[1,2,3,2,1])
# reversed_the_list(lst=[1,2,3,4,5,6])
# reversed_string(string= "Jagdish")
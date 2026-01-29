# Count OVALS from string 

def find_count_of_ovals(str: str):
    """Find number of ovals from list"""
    oval_list = ["a", "e", "i", "o", "u"]
    count = 0
    for char in str:
        if char in oval_list:
            count+=1 

    print("Number of ovals from list is:", count)


def reverse_string(String: str):
    """Reverse string"""
    rev = ""
    for char in String:
        rev = char+rev
    print("Reversed string is:", rev)


def missing_num_from_list(lst: list)-> int:
    """Finding missing num from list"""

    ln = len(lst)+1

    expected_sum = ln * (ln+1) //2
    actual_sum = sum(lst)

    print("Expected sum is :", expected_sum)
    print("Actual sum is :", actual_sum)

    missing_num = expected_sum - actual_sum
    return missing_num


  



    # find_count_of_ovals(str="patil")
    # reverse_string(String="Jagdish ")

print(missing_num_from_list(lst=[1,2,4,5]))
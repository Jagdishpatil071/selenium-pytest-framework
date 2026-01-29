

def reverse_list(numbers: list):
    """Function for reverse string"""
    rev = []
    for i in range(len(numbers)-1, -1, -1):
        rev.append(numbers[i])
    print("Reversed list is:", rev)
    
    return rev

def reversed_string(String= str):
    """Function for reveresed the string"""
    rev_str =[]
    for i in range(len(String)-1, -1, -1):
        rev_str.append(String[i])
    print("Revesed string is :" , rev_str)

    return rev_str

def print_all_element_from_list(list_name: list):
    """Printing all the element from the list"""
    for i in list_name:
        print(i)


def sum_of_the_list(numbers: list):
    """Summation of the list"""
    addition = max(numbers)
    return addition


total = sum_of_the_list(numbers=[1,2,3])
print("Total addition: ", total)

# print_all_element_from_list(list_name=[1,2,3,5])
# reversed_string(String="jagdish")
# reverse_list(numbers=[1,2,3,4,5,])

    



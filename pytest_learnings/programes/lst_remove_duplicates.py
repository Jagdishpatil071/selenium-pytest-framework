"""Remove duplicates from the list"""

def remove_duplicates_from_list(iteams : list):
    """Remove duplicates from the list"""

    new_list = []


    for iteam in iteams:
        if iteam not in new_list:
            new_list.append(iteam)

    print("List after removing duplicates: ", new_list)
    return new_list
    
    
remove_duplicates_from_list(iteams=[10,20,30,30,40,50])







def move_all_zeros_to_left(nums: list):
    """Move all zeroes of list into left"""

    zero_list = []
    non_zero_list = []

    for num in nums:
        if num == 0 :
            zero_list.append(num)
        else:
            non_zero_list.append(num)


    new_list = non_zero_list + zero_list
    print("New list :", new_list)



    print("Number of zeroes list is: ", zero_list)
    print("Number of non zeroes list is: ", non_zero_list)


move_all_zeros_to_left(nums=[0,1,2,3,0])







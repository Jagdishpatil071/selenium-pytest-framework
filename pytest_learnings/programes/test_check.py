# def check_seconf_largest(nums: list):

#     largest = 0
#     second_largest = 0


#     for num in nums:
#         if num > largest:
#             second_largest = largest
#             largest = num

#         elif num > largest and num != largest:
#             second_largest= num
#     print("Seconf largest eleent is:", second_largest)

# check_seconf_largest(nums=[10,20,30])


# def remove_duplicates(nums: list):

#     new_list = []
#     for num in nums:
#         if num not in new_list:
#             new_list.append(num)
#     print("List after removing duplicates:", new_list)

# def find_largest_and_smallest_from_list(nums: list):
#     """2. Find the largest and smallest number in the list"""
#     largest = nums[0]
#     smallest = nums[1]

#     for num in nums:
#         if num > largest:
#             largest = num
        
#         elif num < smallest:
#             smallest = num
        
#     print("Smallest number is:", smallest)
#     print("largest number is:", largest)



# def reverse_list(nums: list):
#     """3. Reverse a list without using reverse()"""

#     rev = []

#     for i in range(len(nums)-1, -1, -1):
#         rev.append(nums[i])

#     print("Reversed list is:", rev)

        


# def check_palidrome_using_reversed(nums: list):
#     """4. Check if a list is a palindrome"""

#     rev =[]
#     for i in range(len(nums)-1, -1, -1):
#         rev.append(nums[i])
#     print("List after reversed:", rev)
#     if nums == rev:
#         print("Given list is palidrome")
#     else:
#         print("Given list is not palidroeme")


# def check_palidrome_using_while_loop(nums: list):
#     left = nums[0]
#     right =len(nums)-1
#     is_palidrome = True

#     while left < right:
#         print("Numbers are not palidrome")
#         if nums[left] != nums[right]:
#             is_palidrome = False
#             break

#         left += 1
#         right   -= 1

#     print("IS Palidrome :", is_palidrome)


# def find_non_repetetive_from_string(nums:list):
#     non_repetetive = []

#     for i in range(len(nums)-1):
#         if nums[i] not in non_repetetive:
#             non_repetetive.append(nums[i])
    
#     print("Non Repetetive list is:", non_repetetive)


# def find_non_repetetive_from_string(nums:list):
#     non_repetetive = []

#     for num in nums:
#         if num not in non_repetetive:
#             non_repetetive.append(num)

#     print("Non Repetetive list is:", non_repetetive)


# def find_second_largest(nums: list):
#     largest = 0 
#     second_largest = 0


#     for num in nums:
#         if num > largest:
#             second_largest = num
#         elif num > largest and num != second_largest:
#             second_largest = num




# find_non_repetetive_from_string(nums=[1,2,3,4,5,5,6,7,5,])



def reversed_string(name: str):

    print("Reversed string is:", "".join(reversed(name)))


reversed_string(name="jagdish")

# check_palidrome_using_while_loop(nums=[1,2,3,2,1])
# check_palidrome_using_reversed(nums=[1,2,3,2,11])
# find_second_largest(nums=[1,2,3,4,6,8])
# reverse_list(nums=[1,2,3,4,5])
# find_largest_and_smallest_from_list(nums=[1,2,3,3,4,5])
# remove_duplicates(nums=[1,2,3,3,4,5])

    


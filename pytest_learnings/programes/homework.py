"""Practice programes"""


def remove_duplicates_from_list(nums: list):
    """Remiving duplucates from the list"""

    non_duplicates_lst = []

    for num in nums:
        if num not in non_duplicates_lst:
            non_duplicates_lst.append(num)

    print("List after removing duplicates:", non_duplicates_lst)



def find_largest_smallest_num(nums: list):
    """Find largest smallest number from list"""
    largest_num = nums[0]
    smallest_num = nums[0]

    for num in nums:
        if num > largest_num:
            largest_num = num
        elif num < smallest_num:
            smallest_num = num
    print("largest number from the list is:", largest_num)
    print("Smallest number from the list is:", smallest_num)


def reverse_list_without_using_reversed(nums: list):
    """Reversed list wihout using reversed"""
    rev = []
    for num in nums:
        rev = [num] +rev 
    
    print("Reversed list is:", rev)


def check_palidrome_list(nums: list):
    """Check palidrome """
    left = 0
    right = len(nums)-1
    is_palidrome = True

    while left < right:
        if nums[left] != nums[right]:
            is_palidrome = False
            break
        left += 1 
        right -= 1
    print("Checking is palidrome:", is_palidrome)


def find_missing_number_from_lst(nums: list):
    """Missing number from list"""

    n = len(nums)+1

    expected_sum = n * (n+1) // 2 
    print("Expacted sum is:", expected_sum)

    actual_sum = sum(nums)
    diff = expected_sum - actual_sum
    print("Missing number is:", diff)

def find_second_largest(nums: list):
    """Finding second largest from the list"""

    largest = 0
    second_largest = 0

    for num in nums:
        if num > largest:
            second_largest = largest
            largest = num
        elif second_largest > num  and num != largest:
            second_largest = num

    print("Second largest element is:", second_largest)

def find_differance_between_two_list(list)



# find_second_largest(nums=[10,20,30,15])    

# find_missing_number_from_lst(nums=[1,2,3,5])
# check_palidrome_list(nums=[1,2,3,2,1])
# reverse_list_without_using_reversed(nums=[10,20,30,50,15])
# find_largest_smallest_num(nums=[10,20,30,50,15])
# remove_duplicates_from_list(nums=[1,2,3,3,4,2,5])
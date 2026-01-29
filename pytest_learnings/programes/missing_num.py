"""7. Find missing number in list (1 to n)

Input: [1,2,4,5]
Output: 3"""


def missing_number_from_list(nums: list):
    """Finding missing number from list"""

    n = len(nums)+1
    expected_sum = n * (n+1) // 2
    print("Expected sum is is:", expected_sum)


    actual_sum = sum(nums)
    print("Actual summations is :", actual_sum)

    missing_number = expected_sum - actual_sum

    print("Missing number is:", missing_number)

missing_number_from_list(nums=[1,2,3,5])


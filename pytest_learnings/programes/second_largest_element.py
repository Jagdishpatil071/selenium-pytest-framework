"""6. Find second largest number in list

Input: [10, 40, 30, 20]
Output: 30"""


def find_second_largest_element(nums: list):
    """Find second largest element"""

    largest = float('-inf')
    second_largest = float('inf')
    for num in nums:
        if num > largest:
            second_largest = largest
            largest = num
        elif second_largest > num > second_largest:
            second_largest = num
    print("Second largets element is:", second_largest)


find_second_largest_element(nums=[10,20,30,15])





"""3. Reverse a list without using reverse()

Input: [1, 2, 3, 4]
Output: [4, 3, 2, 1]"""


def reversed_list(nums: list):
    """Reversed list"""
    rev = []

    for i in range(len(nums)-1, -1, -1):
        rev.append(nums[i])

    print("reversed lists is :", rev)

reversed_list(nums=[10,20,30])

"""Check the number is palindrome"""


def check_palidrome(nums: list):
    """Check the list is palidorome"""

    left = nums[0]
    right = len(nums)-1
    is_palidrome = True

    while left < right:
        if nums[left] != nums[right]:
            is_palidrome = False
            break

        left+= 1
        right-=1

    print("is falidrome ", is_palidrome)

check_palidrome(nums=[2, 3, 2, 1])

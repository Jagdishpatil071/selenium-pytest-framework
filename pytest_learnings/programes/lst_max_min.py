"""Finding maximum minimim number from list"""


def find_maximum_minimum(numbers: list):
    """Finding maximum minimim number from list"""
    largest_num = numbers[0]
    smallest_num = numbers[0]


    for n in numbers:
        if n > largest_num:
            largest_num = n 
        if n  < smallest_num:
            smallest_num = n

    print("Smallest number is:", smallest_num)
    print("largest number is: ", largest_num)

find_maximum_minimum(numbers=[100,300,40,20, 100])

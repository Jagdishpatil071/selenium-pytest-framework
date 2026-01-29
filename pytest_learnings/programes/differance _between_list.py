def diff_between_two_list(iteam1: list, iteam2: list):
    """Finding the differance between two lists"""

    diff_list = []

    # for iteam in iteam1:
    #     if iteam not in iteam2:
    #         diff_list.append(iteam)

    diff_list = [x for x in iteam1 if x not in iteam2]



    print("Differance of two list is:", diff_list)

            






diff_between_two_list(iteam1=[1,2,3], iteam2=[2, 4])
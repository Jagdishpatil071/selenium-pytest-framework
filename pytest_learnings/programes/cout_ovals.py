def count_ovals(string: str):
    """count vovas in string"""

    count = 0

    # for ch in string:
    #     if ch in voval:
    #         count+=1

    count = [1 for ch in string if ch in "aeiou"]

    print("Number of ovals in string is:", sum(count))

count_ovals(string="Jagdish")
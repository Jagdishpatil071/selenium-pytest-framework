"""Extract number fro. the strigng"""

def extract_number_from_string(string: str):
    """Extract number from the string"""
    nums = []

    for ch in string:
        if ch.isdigit():

            nums.append(int(ch))
    
    print("Nubers from sring is:", nums)


extract_number_from_string(string="Jagdish123AA")

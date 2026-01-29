


def reverse_string_with_for_loop(string: str):
    """Reverse string with for loop"""
    rev = ""
    for char in string:
        rev = char+rev
    print("Reversed string is:", rev)


def reversed_string_inbuild_function(string: str):
    """Reversed string with inbuild function"""
    reversed_string = "".join(reversed(string))
    print("Reveresed string with using inbuild function is:", reversed_string)

def reversed_string_with_slicing(string: str):
    """Reversed string with slicing"""
    print("Reversed string with slicing is:", string[::-1])


reverse_string_with_for_loop(string="I am jagdish Patil")
reversed_string_inbuild_function(string="ALC")
reversed_string_with_slicing(string="Project")
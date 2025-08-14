"""
:type  param_1: str
:type  param_2: str  # single character
:rtype: int
"""
def my_string_index(param_1, param_2):
    for i in range(len(param_1)):
        if param_1[i] == param_2:
            return i
    return -1  # if not found

# Example tests — COMMENT THESE OUT before submission
# print(my_string_index("helLo", "L"))  # Expected: 3
# print(my_string_index("hello", "z"))  # Expected: -1
# print(my_string_index("abc", "a"))    # Expected: 0

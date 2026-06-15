# Built-in imports

def is_palindrome(s: str) -> bool:
    """
    To check if a string is a palindrome

    Input type: string
    Return type: Boolean
    """
    # Base case: empty string or single character
    if len(s) <= 1:
        return True

    # If first and last character dont match 
    if s[0] != s[-1]:
        return False

    # Recursive call on middle part
    return is_palindrome(s[1:-1])


def generate_permutations(s): #generate_permutations(s: str) -> list[str]
    """
    To generate permutations of a string

    Input type: string
    Return type: list 
    """
    perms = []

    #Base case; empty string or single character
    if len(s) <= 1:
        return [s]

    # Choose each character as the first character
    for i in range(len(s)):
        first = s[i]
        remaining = s[:i] + s[i+1:]

        # Generate permutations of the remaining characters
        for perm in generate_permutations(remaining):
            perms.append(first + perm)

    return perms
    

def num_paths(m: int, n: int) -> int:
    # Base case: only one way if one dimension is 0
    if m == 0 or n == 0:
        return 1

    return num_paths(m - 1, n) + num_paths(m, n - 1)



print(is_palindrome("racecar"))  # Output: True
print(is_palindrome("hello"))    # Output: False
print(is_palindrome("a"))        # Output: True  (single character)
print(is_palindrome(""))         # Output: True  (empty string)    
print(generate_permutations("abc"))   # Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']
print(generate_permutations("ab"))    # Output: ['ab', 'ba']
print(generate_permutations("a"))     # Output: ['a']
print(generate_permutations(""))      # Output: ['']
print(num_paths(2, 2))  # Output: 6
print(num_paths(1, 1))  # Output: 2
print(num_paths(3, 2))  # Output: 10
print(num_paths(0, 5))  # Output: 1

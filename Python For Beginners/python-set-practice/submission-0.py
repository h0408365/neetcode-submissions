from typing import List

def contains_duplicate(words: List[str]) -> bool:
    list_len = len(words)
    my_set = set(words)
    my_set_len = len(my_set)

    if my_set_len < list_len:
        return True
    else:
        return False

# do not modify code below this line
print(contains_duplicate(["hello", "world", "hello"]))
print(contains_duplicate(["hello", "world", "i", "am", "great"]))
print(contains_duplicate(["hello", "hello", "hello"]))
print(contains_duplicate(["Hello", "hellooo", "hello"]))

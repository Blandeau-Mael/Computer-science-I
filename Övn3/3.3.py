import unittest

def mode(numbers):
    """Computes the mode of a list. 
    If two values are as reccurent the function gives the smallest one.

    Args:
        list with ints.
    Returns:
        mode(int), the value of the mode
        None if the list is empty
    Raises:
        TypeError: the list has a str, cant compare to an int (sort)
    Time complexity:
        O(n log n), O(n log n) and O(n)-> O(n log n)
    """
    
    if numbers == []:
        return None
    
    numbers.sort()  # O(n log n) https://wiki.python.org/moin/TimeComplexity
    
    max_count = 0
    current_count = 1
    mode_value = numbers[0]

    for i in range(1, len(numbers)):  # O(n), den går igenom hela listan en gång (< O(n logn))
        if numbers[i] == numbers[i - 1]: 
            current_count += 1
        else: #om det blir ett annorlunda tal
            if current_count > max_count:
                max_count = current_count
                mode_value = numbers[i - 1]
            current_count = 1
    
    if current_count > max_count:
        mode_value = numbers[-1]

    return mode_value


class TestExample(unittest.TestCase):
    def test_mode(self):
        """Tests the function sort."""
        assert mode([1, 5, 8, 9, 3, 7, 14]) == 1
        assert mode([4, 1, 4, 1, 6]) == 1
        assert mode([]) == None
        assert mode([2, 2, 2, 2]) == 2
        assert mode([0, 0, 0, 1]) == 0
        return "Check"

if __name__ == "__main__":
    test = TestExample()
    print(test.test_mode())
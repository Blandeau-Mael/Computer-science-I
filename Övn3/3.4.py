import unittest

def partition_negatives(vector):
    """Sort the list into negative ints first, then all positive ints.

    Args:
        list with positive and negative ints in random order.
    Returns:
        list with negative ints first, then all positive ints..
    Raises:
        Error: the list has a str, cant compare to an int
    Time complexity:
        O(n) because we go through the list once and the operations we do for each step are O(1)    
    """
    left = 0 
    
    for right in range(len(vector)):
        #loop invariant: Alla element till vänster om left är negativa,
        #alla element mellan left och right är positiva, alla element till höger om right är okända
        if vector[right] < 0:
            vector[left], vector[right] = vector[right], vector[left]
            left += 1
    
    return vector


class TestExample(unittest.TestCase):
    def test_partition_negatives(self):
        """Tests the function sort."""
        assert partition_negatives([1, 5, 8, 9, 3, 7, 14]) == [1, 5, 8, 9, 3, 7, 14]
        assert partition_negatives([]) == []
        assert partition_negatives([0, 0, 0, 1]) == [0, 0, 0, 1]
        assert partition_negatives([1]) == [1]
        assert partition_negatives([-1]) == [-1]
        assert partition_negatives([-1, 1]) == [-1, 1]
        assert partition_negatives([1, -1]) == [-1, 1]
        assert partition_negatives([1, 1]) == [1, 1]
        assert partition_negatives([-1, -1]) == [-1, -1]
        return "Check"

if __name__ == "__main__":
    test = TestExample()
    print(test.test_partition_negatives())
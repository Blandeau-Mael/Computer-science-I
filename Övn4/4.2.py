import unittest

def sort(arr, k):
    """Sorts a list of ints smaller or equal to k. 

    Arg1:
        arr, list if ints smaller or equal to k.
    Arg2:
        k, int
    Returns:
        A new list with the same elements as arr but sorted
    Raises:
        Error: if there is an element in the list bigger than k
    Time Complexity:
        O(n+k) Because its the biggest, it should be linear for all k that are not a function of n.
    """
   
    count = [0] * (k + 1) #Time Complexity O(k): initialise a list of size k+1

 
    for i in range(len(arr)): #Time Complexity O(n): goes through arr once, the operation is O(1)
        count[arr[i]] += 1


    sorted_arr = []
    for num in range(k + 1): #Time Complexity O(k): it goes in range to k+1
        sorted_arr.extend([num] * count[num]) #In total you are going to append n elements
    #Together we get time complexity here of O(n+k)

    return sorted_arr

class TestExample(unittest.TestCase):
    def test_sort(self):
        """Tests the function sort."""
        assert sort([1, 5, 8, 9, 3, 7, 14], 14) == [1, 3, 5, 7, 8, 9, 14]
        assert sort([4, 1, 4, 1, 6], 6) == [1, 1, 4, 4, 6]
        assert sort([], 0) == []
        assert sort([2, 2, 2, 2], 2) == [2, 2, 2, 2]
        assert sort([0, 0, 0, 1], 1) == [0, 0, 0, 1]
        return "Check"

if __name__ == "__main__":
    test = TestExample()
    print(test.test_sort())
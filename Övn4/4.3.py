import unittest

def sort(arr):
    """Sorts a list of ints where there are many duplicates/multiples

    Arg:
        arr, list where there are many duplicates/multiples.   
    Returns:
        A new list with the same elements as arr but sorted
    Raises:
        Type error: If there are not only ints in arr
    Time Complexity:
        O(n+klogk) = O(n) + O(klogk) + O(n), it should be linear for all k that are not a function of n.
    """
    #Vi initierar våran dictionary
    count = {}
    
    #Vi räknar hur många gånger varje tal kommer upp
    for num in arr: #O(n), vi går igenom listan en gång och gör operationer som är O(1)
        if num in count:
            count[num] += 1
        else:
            count[num] = 1

    #Vi sorterar de olika talen som vi har
    unique_keys = sorted(count.keys()) #Vi har k olika tal, per definition av sorted så har vi O(k logk) https://wiki.python.org/moin/TimeComplexity

    #Initierar svarslistan
    sorted_arr = []
    
    #Gör svarslistan genom att lägga till de unika talen i ordning och hur många av de det skall vara
    for key in unique_keys:
        sorted_arr.extend([key] * count[key]) #Extend tar O(n) totalt eftersom vi lägger till n element https://wiki.python.org/moin/TimeComplexity

    #returnerar svarslistan som är sorterad
    return sorted_arr

class TestExample(unittest.TestCase):
    def test_sort(self):
        """Tests the function sort."""
        assert sort([1, 5, 8, 9, 3, 7, 14, 8]) == [1, 3, 5, 7, 8, 8, 9, 14]
        assert sort([4, 1, 4, 4, 6]) == [1, 4, 4, 4, 6]
        assert sort([]) == []
        assert sort([2, 2, 2, 2]) == [2, 2, 2, 2]
        assert sort([0, 0, 0, 1]) == [0, 0, 0, 1]
        return "Check"

if __name__ == "__main__":
    test = TestExample()
    print(test.test_sort())
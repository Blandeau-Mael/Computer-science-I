import unittest

from BinärtTräd import BinaryTree

def compare(node, int:int):
    """Compares the elements of a binary tree to see how many are bigger. 

    Arg1:
        root of a binary tree.
    Arg2:
        int that we compare against
    Returns:
        counter (int), the amount of elements that are bigger
    Raises:
        TypeError: the tree has a str, cant compare to an int
    Time Complexity:
        O(n) because we go through all the nodes/elements of the tree
    """
    
    counter=[0] #använder listor för att de är mutable
    compare_recursive(node, int, counter)
    return counter[0]
    
def compare_recursive(node, int, counter):
    """helper recursive function to compare. 
    Goes to the right and left of current node to go to all the elements.
    
    Arg1:
        node of a binary tree.
    Arg2:
        int tat we compare against
    Arg3:
        current counter (int)
    """
    if node is None:
        return
    elif int < node.data:
        counter[0]+= 1
    compare_recursive(node.right, int, counter)
    compare_recursive(node.left, int, counter)
    return


class TestExample(unittest.TestCase):
    def test_compare(self):
        tree = BinaryTree()
        compare(tree.root, 1)
        tree.insert(1)
        tree.insert(2)
        tree.insert(3)
        tree.insert(4)
        tree.insert(5)
        tree.insert(6)
        tree.insert(7)
        test.assertEqual(compare(tree.root, 1), 6)
        test.assertEqual(compare(tree.root, -1), 7)
        test.assertEqual(compare(tree.root, 7), 0)
        return 'check'
        
if __name__ == "__main__":
    test = TestExample()
    print(test.test_compare())
import unittest

from BinärtTräd import BinaryTree

class TestExample(unittest.TestCase):
    
    def test_emptyTree(self):
        tree = BinaryTree()
        self.assertEqual(tree.amount, 0)
        self.assertIsNone(tree.root)
        print('ckeck')
        
    def test_insert(self):
        tree = BinaryTree()
        tree.insert('A')
        tree.insert('B')
        tree.insert('C')
        self.assertEqual(tree.amount, 3)
        self.assertEqual(tree.exist('A'), True)
        self.assertEqual(tree.exist('B'), True)
        self.assertEqual(tree.str(), 'A B C')
        tree.insert(1)
        self.assertEqual(tree.str(), 'A B C')
        return print('ckeck')
        
    def test_exist(self):
        tree = BinaryTree()
        self.assertEqual(tree.exist('A'), False)
        tree.insert('A')
        tree.insert('B')
        tree.insert('C')
        self.assertEqual(tree.exist('A'), True)
        self.assertEqual(tree.exist('D'), False)
        self.assertEqual(tree.exist(1), False)
        return print('ckeck')
        
    def test_len(self):
        tree = BinaryTree()
        self.assertEqual(tree.len(), 0)
        tree.insert('A')
        self.assertEqual(tree.len(), 1)
        return print('ckeck')
        
    def test_str(self):
        tree = BinaryTree()
        self.assertEqual(tree.str(), '')
        tree.insert('A')
        tree.insert(1)
        tree.insert('C')
        tree.insert('B')
        self.assertEqual(tree.str(), 'A B C')
        print('ckeck')
        return
        
        
if __name__ == "__main__":
    test = TestExample()
    test.test_emptyTree()
    test.test_insert()
    test.test_exist()
    test.test_len()
    test.test_str()

        
        
        
    
        
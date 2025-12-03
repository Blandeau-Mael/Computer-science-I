class Node:
    ''' A node element that stores a value of type T'''
    def __init__(self, T): #T has to be a string
        '''Constant time O(1)'''
        if isinstance(T, str):
            self.data = T
        else:
            self.data = None
        self.right = None
        self.left = None

class BinaryTree:
    ''' A Binary tree with nodes of value T and 2 subtrees '''
    
    def __init__(self):
        '''Create an empty root of a binary tree
        Constant time O(1)'''
        self.root = None
        self.amount = 0
        
        
    def insert(self, x):
        '''Adds a new node with data x to the right place in the current tree. 
        At every node it compares the data and chooses to go left or right.
        It has to maximum go O(n) if the tree is completly unbalanced (with insert_recursive)'''
        if isinstance(x, str):
            x = x
        else:
            return
        if self.root is None:
            self.root = Node(x)
            self.amount += 1
        else:
            self.insert_recursive(self.root, x)

    def insert_recursive(self, current, x):
        '''Recursive helper function to insert a new node, it also takes in current node as input'''
        if x < current.data:
            if current.left is None:
                current.left = Node(x)
                self.amount += 1
            else:
                self.insert_recursive(current.left, x)
        elif x > current.data:
            if current.right is None:
                current.right = Node(x)
                self.amount += 1
            else:
                self.insert_recursive(current.right, x)
        else:
            return None #Om de är exakt samma sträng (varken större eller mindre)
        
    def exist(self, x):
        '''This method checks if an element x exists in the tree. We input x.
        It has to maximum go O(n) if the tree is completly unbalanced (with insert_recursive)'''
        if isinstance(x, str):
            x = x
        else:
            return False
        return self.exist_recursive(self.root, x)
        
    def exist_recursive(self, current, x):
        '''Recursive helper function to exist, it also takes in current node as input'''
        if current is None:
            return False
        if x == current.data: # if it exists in the root where we are
            return True
        if x < current.data:
            return self.exist_recursive(current.left, x)
        if x > current.data:
            return self.exist_recursive(current.right, x)
            
    def len(self):
        '''Returns the amout of elements in the tree.
        No inputs.
        Time complexity O(1)'''
        return self.amount
    
    def str(self):
        '''Returns a string with all elements in alphabetical order, separated by spaces.
        No inputs.
        Time complexity is O(n) as it has to go through all te elements and add them together.'''
        elements = self.list_recursive(self.root)
        return ' '.join(elements)

    def list_recursive(self, current):
        '''Helper recursive function for str. Has extra input current.'''
        if current is None:
            return []
        # Traverse left, visit current, then traverse right
        return self.list_recursive(current.left) + [current.data] + self.list_recursive(current.right)
  
if __name__ == "__main__":
    tree = BinaryTree()
    tree.insert('A')
    tree.insert('a')
    tree.insert('C')
    tree.insert('C')
    tree.insert('B')
    tree.insert(1)
    print(tree.exist('A'))
    print(tree.exist('B'))
    print(tree.str())
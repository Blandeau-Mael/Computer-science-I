import random

class Node:
    ''' A node element that stores a value of type T'''
    def __init__(self, T): #T has to be a string
        '''Constant time O(1)'''
        if isinstance(T, str):
            self.data = T
        else:
            self.data = None
        self.prio = random.randint(1, 10000) #Every node has a random priority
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
        '''Insert a new node in the tree and return the updated tree. 
        At every node, it compares the data and chooses to go left or right.
        Also performs rotations based on priority.
        It has time complexity O(log(n)) for it is now random so it becomes T(n)= C*log n '''
        if isinstance(x, str):
            new_node = Node(x) 
        else:
            return None  # If x is not a string, do nothing
        
        if self.root is None:
            self.root = new_node
            self.amount += 1
        else:
            self.root = self.insert_recursive(self.root, new_node)
        
    def insert_recursive(self, tree, node):
        '''Recursive helper function to insert a new node and rotate based on priority.'''
        if tree is None:
            return node

        if node.data < tree.data:
            tree.left = self.insert_recursive(tree.left, node)
            if tree.prio > tree.left.prio:
                tree = self.rotate_right(tree)
        else:
            tree.right = self.insert_recursive(tree.right, node)
            if tree.prio > tree.right.prio:
                tree = self.rotate_left(tree)
        return tree

    def rotate_right(self, tree):
        '''Perform a right rotation on the tree.'''
        new_root = tree.left
        tree.left = new_root.right
        new_root.right = tree
        return new_root

    def rotate_left(self, tree):
        '''Perform a left rotation on the tree.'''
        new_root = tree.right
        tree.right = new_root.left
        new_root.left = tree
        return new_root
        
    def exist(self, x):
        '''This method checks if an element x exists in the tree. We input x.
        It has time complexity O(log(n)) for it is now random so it becomes T(n)= C*log n'''
        if isinstance(x, str):
            x = x
        else:
            return False
        return self.exist_recursive(self.root, x)
        
    def exist_recursive(self, current, x):
        '''Recursive helper function to exist, it also takes in current node as input'''
        if current is None:
            return False
        if current.data is None:  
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
    
    def depth(self):
        '''Returns the depth of the binary tree.
        No inputs.
        Time complexity O(n) as it has to traverse all nodes.'''
        return self.depth_recursive(self.root)
        
    def depth_recursive(self, current):
        '''Helper recursive function to calculate depth.'''
        if current is None:
            return 0
        left_depth = self.depth_recursive(current.left)
        right_depth = self.depth_recursive(current.right)
        return max(left_depth, right_depth) + 1
    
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
    for i in range(0, 1000):
        tree.insert(str(i))
    print(tree.depth())
    print(tree.str())
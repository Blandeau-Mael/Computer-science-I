class ListElement:
    # A list element that stores a value of type T
    def __init__(self, T):
        # Constant time W(1)
        self.data = T
        self.next = None

class LinkedList:
    # A singly linked list of elements of type T.
    
    def __init__(self):
        # Create an empty list.
        # Constant time W(1)
        self.first = None
        self.last = None
        self._size = 0
    
    def addFirst(self, element):
        # Insert the given element at the beginning of this list.
        # Constant time W(1)
        new_element = ListElement(element)
        if self.first is None:
            self.first = self.last = new_element
        else:
            new_element.next = self.first
            self.first = new_element
        self._size += 1
    
    def addLast(self, element):
        # Insert the given element at the end of this list.
        # Constant time W(1)
        new_element = ListElement(element)
        if self.last is None:
            self.first = self.last = new_element
        else:
            self.last.next = new_element
            self.last = new_element
        self._size += 1
    
    def getFirst(self):
        # Return the first element of this list.
        # Return none if the list is empty.
        # Constant time W(1)
        if self.first:
            return self.first.data 
        else:
            return None
    
    def getLast(self):
        # Return the last element of this list.
        # Return none if the list is empty.
        # Constant time W(1)
        if self.first:
            return self.last.data 
        else:
            return None
    
    def get(self, index):
        # Ensure index is an integer
        if not isinstance(index, int):
            return None
        # Return the element at the specified position in this list.
        # Return none if index is out of bounds.
        # Time complexity is W(n - index) -> it has an index so we need to traverse the list until index
        if index < 0 or index >= self._size:
            return None
        current = self.first
        for i in range(index):
            current = current.next
        return current.data
    
    def removeFirst(self):
        # Remove and returns the first element from this list.
        # Return none if the list is empty.
        # Constant Time W(1)
        if self.first is None:
            return None
        removed_data = self.first.data
        self.first = self.first.next
        if self.first is None:
            self.last = None
        self._size -= 1
        return removed_data
    
    def clear(self):
        # Remove all elements from this list.
        # Constant time W(1)
        self.first = self.last = None
        self._size = 0
    
    def size(self):
        # Return the number of elements in this list.
        # Constant time W(1)
        return self._size
    
    def string(self):
        # Return a string representation of this list.
        # The elements are enclosed in square brackets ("[]").
        # Adjacent elements are separated by ", ".
        # Time complexity is W(n) -> it has to go through the whole list
        elements = []
        current = self.first
        while current:
            elements.append(str(current.data))
            current = current.next
        return "[" + ", ".join(elements) + "]"

if __name__ == "__main__":
    list = LinkedList()
    
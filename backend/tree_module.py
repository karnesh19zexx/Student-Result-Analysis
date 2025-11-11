# backend/tree_module.py

class Node:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, roll, name, marks):
        """Insert a student record into the BST."""
        new_node = Node(roll, name, marks)

        # If empty tree
        if self.root is None:
            self.root = new_node
            return

        # Otherwise find the correct place
        current = self.root
        while True:
            if roll < current.roll:
                if current.left is None:
                    current.left = new_node
                    break
                current = current.left
            elif roll > current.roll:
                if current.right is None:
                    current.right = new_node
                    break
                current = current.right
            else:
                # If same roll number, update existing data
                current.name = name
                current.marks = marks
                break

    def inorder(self, node):
        """Return all student records sorted by roll number."""
        if node is None:
            return []
        return self.inorder(node.left) + [(node.roll, node.name, node.marks)] + self.inorder(node.right)

    def search(self, roll):
        """Search for a student by roll number."""
        current = self.root
        while current:
            if roll == current.roll:
                return (current.roll, current.name, current.marks)
            elif roll < current.roll:
                current = current.left
            else:
                current = current.right
        return None

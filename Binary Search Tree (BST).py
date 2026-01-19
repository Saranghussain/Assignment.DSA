# Node class
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


# BST class
class BST:
    def __init__(self):
        self.root = None

    # Insert node
    def insert(self, root, key):
        if root is None:
            return Node(key)
        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)
        return root

    # Inorder traversal (Left, Root, Right)
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.key, end=" ")
            self.inorder(root.right)

    # Preorder traversal (Root, Left, Right)
    def preorder(self, root):
        if root:
            print(root.key, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    # Postorder traversal (Left, Right, Root)
    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.key, end=" ")

    # Search element
    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    # Find minimum node
    def find_min(self, root):
        current = root
        while current.left:
            current = current.left
        return current

    # Find maximum node
    def find_max(self, root):
        current = root
        while current.right:
            current = current.right
        return current

    # Delete node
    def delete(self, root, key):
        if root is None:
            return root
        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            # Node with one child or no child
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            # Node with two children: get inorder successor
            temp = self.find_min(root.right)
            root.key = temp.key
            root.right = self.delete(root.right, temp.key)
        return root

    # Count total nodes
    def count_nodes(self, root):
        if root is None:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)

    # Count leaf nodes
    def count_leaf_nodes(self, root):
        if root is None:
            return 0
        if root.left is None and root.right is None:
            return 1
        return self.count_leaf_nodes(root.left) + self.count_leaf_nodes(root.right)

    # Height of tree
    def height(self, root):
        if root is None:
            return 0
        return 1 + max(self.height(root.left), self.height(root.right))


def main():
    bst = BST()
    keys = [50, 30, 70, 20, 40, 60, 80]

    # Insert nodes
    for key in keys:
        bst.root = bst.insert(bst.root, key)

    # 1. Traversals
    print("Inorder traversal:", end=" ")
    bst.inorder(bst.root)
    print()

    print("Preorder traversal:", end=" ")
    bst.preorder(bst.root)
    print()

    print("Postorder traversal:", end=" ")
    bst.postorder(bst.root)
    print()

    # 2. Search element 60
    result = bst.search(bst.root, 60)
    print("Search 60:", "Found" if result else "Not Found")

    # 3. Delete node 80
    bst.root = bst.delete(bst.root, 80)
    print("After deleting 80, Inorder traversal:", end=" ")
    bst.inorder(bst.root)
    print()

    # 4. Find min and max
    print("Minimum value in BST:", bst.find_min(bst.root).key)
    print("Maximum value in BST:", bst.find_max(bst.root).key)

    # 5. Count total and leaf nodes
    print("Total nodes:", bst.count_nodes(bst.root))
    print("Leaf nodes:", bst.count_leaf_nodes(bst.root))

    # Tree height
    print("Height of BST:", bst.height(bst.root))


if __name__ == "__main__":
    main()

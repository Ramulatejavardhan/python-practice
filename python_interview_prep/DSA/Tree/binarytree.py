class node():
    def __init__(self,root):
        self.root=root
        self.left=None
        self.right=None
root=node(40)
root.left=node(20)
root.right=node(60)
root.left.left=node(10)
root.left.right=node(30)
root.right.left=node(50)
root.right.right=node(70)
print(root.root,root.left.root,root.right.root,root.left.left.root,root.left.right.root,root.right.left.root,root.right.right.root)
class node():
    def __init__(self,d):
        self.d=d
        self.left=None
        self.right=None
root=node(12)
print(root.d,root.left,root.right)
lchild=node(6)
root.left=lchild
print(root.left.d)

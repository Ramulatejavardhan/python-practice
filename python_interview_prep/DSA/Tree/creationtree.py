class node():
    def __init__(self,d):
        self.d=d
        self.left=None
        self.right=None
root=node(12)
# print(root.d,root.left,root.right)
lchild=node(6)
root.left=lchild
# print(root.left)
rchild=node(9)
root.right=rchild
# print(root.d,root.left.d,root.right.d)
childl=node(2)
root.left.left=childl
childr=node(4)
root.left.right=childr
# print(root.left.left.d,root.left.right.d)
import LinkedBinaryTree

A = LinkedBinaryTree()

A.add_root('/')
a1 = A.root()

a2 = A.add_left(a1, '+')
a3 = A.add_right(a1, '-')

a4 = A.add_left(a2, '/')
a5 = A.add_right(a2, '5')
a6 = A.add_left(a3, '5')
a7 = A.add_right(a3, '1')

a8 = A.add_left(a4, '18')
a9 = A.add_right(a4, '9')

B = LinkedBinaryTree()

B.add_root('a')
b1 = B.root()

b2 = B.add_left(b1, 'd')
b3 = B.add_right(b1, 'e')

b4 = B.add_left(b2, 'x')
b5 = B.add_right(b2, 'z')
b6 = B.add_left(b3, 'b')
b7 = B.add_right(b3, 'k')

b8 = B.add_left(b4, 'f')

C = LinkedBinaryTree()

C.add_root('3')
c1 = C.root()

c2 = C.add_left(c1, '4')

c3 = C.add_left(c2, '8')
c4 = C.add_right(c2, '5')

c5 = C.add_left(c3, '1')
c6 = C.add_left(c4, '7')

c7 = C.add_left(c5, '6')
c8 = C.add_right(c5, '9')
c9 = C.add_left(c6, '3')

c10 = C.add_left(c7, '0')
c11 = C.add_left(c8, '3')

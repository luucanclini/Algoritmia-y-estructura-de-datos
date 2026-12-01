import LinkedTree

A = LinkedTree()

A.create_root(1)
a1 = A.root()

a2 = A.add_last_child(a1,2)
a3 = A.add_last_child(a1,3)

a4 = A.add_last_child(a2,4)
a5 = A.add_last_child(a2,5)
a6 = A.add_last_child(a3,6)
a7 = A.add_last_child(a3,7)

a8 = A.add_last_child(a4,8)
a9 = A.add_last_child(a4,9)
a10 = A.add_last_child(a5,10)
a11 = A.add_last_child(a6,11)
a12 = A.add_last_child(a7,12)

a13 = A.add_last_child(a11,13)
a14 = A.add_last_child(a12,14)

a15 = A.add_last_child(a14,15)

B = LinkedTree()

B.create_root('a')
b1 = B.root()

b2 = B.add_last_child(b1,'d')
b3 = B.add_last_child(b1,'v')
b4 = B.add_last_child(b1,'e')

b5 = B.add_last_child(b2,'x')
b6 = B.add_last_child(b2,'y')
b7 = B.add_last_child(b2,'z')
b8 = B.add_last_child(b3,'u')
b9 = B.add_last_child(b4,'b')
b10 = B.add_last_child(b4,'k')

b11 = B.add_last_child(b5,'f')
b12 = B.add_last_child(b6,'n')
b13 = B.add_last_child(b8,'t')

b14 = B.add_last_child(a13,'h')

b15 = B.add_last_child(a14,'p')

C = LinkedTree()

C.create_root(3)
c1 = C.root()

c2 = C.add_last_child(c1,4)

c3 = C.add_last_child(c2,8)
c4 = C.add_last_child(c2,9)
c5 = C.add_last_child(c2,5)

c6 = C.add_last_child(c3,1)
c7 = C.add_last_child(c4,4)
c8 = C.add_last_child(c5,7)

c9 = C.add_last_child(c6,6)
c10 = C.add_last_child(c6,9)
c11 = C.add_last_child(c8,3)

c12 = C.add_last_child(c9,0)
c13 = C.add_last_child(c10,3)

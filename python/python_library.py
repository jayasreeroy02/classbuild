class library():
    def books(self):
        print("Books are available in the library")

class borrow():
    def __init__(self):
        self.library =library()
b = borrow()
b.library.books()
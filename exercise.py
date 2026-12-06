class library:
    def __init__(self):
        self.nobooks = 0
        self.books = []

    def addbook(self,book):
        self.books.append(book)
        self.nobooks = len(self.books)
    def showbooks(self):
        print(f"the library has {self.nobooks} books")
        for book in self.books:
            print(book)


  
l1 = library()
l1.addbook("Python")
l1.addbook("Java")
l1.addbook("C++")
l1.showbooks() 
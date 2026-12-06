class ParentClass :
    def parent_method(self):
        print("This is parent method")
class ChildClass(ParentClass):
    def parent_method(self):
        print("Balak Bahi")
        super().parent_method()
    def child_method(self):
        print("This is child method")
child_object = ChildClass()
child_object.parent_method()
child_object.child_method()



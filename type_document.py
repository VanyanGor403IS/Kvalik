class TypeDocument:
    def __init__(self, typeDocument_id, name):
        self.typeDocument_id= int(typeDocument_id)
        self.name= name

    def __str__(self):
        return f"typeDocument_id= {self.typeDocument_id}, name= {self.name}"
    def __repr__(self):
        return self.__str__()
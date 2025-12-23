class Document:
    def __init__(self, document_id, name, num, typeDocument_id, otdeli_idOut, otdeli_idIn, date):
        self.document_id = int(document_id)
        self.name = name
        self.num = int(num)
        self.typeDocument_id = int(typeDocument_id)
        self.otdeli_idOut = int(otdeli_idOut)
        self.otdeli_idIn = int(otdeli_idIn)
        self.date = date
    def __str__(self):
        return f"document_id= {self.document_id}, name= {self.name}, num= {self.num}, typeDocument_id= {self.typeDocument_id}, otdeli_idOut= {self.otdeli_idOut}, otdeli_idIn= {self.otdeli_idIn}, date= {self.date}"
    def __repr__(self):
        return self.__str__()
class Otdeli:
    def __init__(self, otdeli_id, name):
        self.otdeli_id = int(otdeli_id)
        self.name = name

    def __str__(self):
        return f"otdeli_id= {self.otdeli_id}, name= {self.name}"
    def __repr__(self):
        return self.__str__()
import json
from type_document import TypeDocument
from otdel import Otdeli
from document import Document
class Cancelyariy:
    def __init__(self):
        self.type_document = {}
        self.otdel = {}
        self.document = []


    def load_typeDocument(self):
        with open("type_document.txt", "r", encoding="utf-8") as file:
            for line in file:
                typeDocument_id, name= line.strip().split(";")
                typeDocument_id = int(typeDocument_id)

                typeDocument= TypeDocument(typeDocument_id, name)
                self.type_document[typeDocument_id]= typeDocument

    def load_otdel(self):
        with open("otdel.txt", "r", encoding="utf-8") as file:
            for line in file:
                otdeli_id, name = line.strip().split(";")
                otdeli_id = int(otdeli_id)

                otdel = Otdeli(otdeli_id, name)
                self.otdel[otdeli_id] = otdel

    def load_document(self):
        with open("document.txt", "r", encoding="utf-8") as file:
            for line in file:
                document_id, name, num, typeDocument_id, otdeli_idOut, otdeli_idIn, date = line.strip().split(";")
                document_id= int(document_id)
                num= int(num)
                typeDocument_id= int(typeDocument_id)
                otdeli_idOut= int(otdeli_idOut)
                otdeli_idIn= int(otdeli_idIn)

                document = Document(document_id, name, num, typeDocument_id, otdeli_idOut, otdeli_idIn, date)
                self.document.append(document)

#отпечатать перечень служебных записок планового отдела
    def sluzhebnye_zapiski_plan_otdela(self):
        result = []
        type_doc_id = None
        plan_otdel_id = None
        for td in self.type_document.values():
            if td.name == "Служебная записка":
                type_doc_id = td.typeDocument_id
        for otdel in self.otdel.values():
            if otdel.name == "Плановый отдел":
                plan_otdel_id = otdel.otdeli_id
        for doc in self.document:
            if doc.typeDocument_id == type_doc_id and doc.otdeli_idIn == plan_otdel_id:
                result.append({
                    "document_id": doc.document_id,
                    "name": doc.name,
                    "num": doc.num,
                    "date": doc.date
                })
        return result

    def save_json(self):
        save_zapiski_plan_otdela= self.sluzhebnye_zapiski_plan_otdela()
        with open("zapiski_plan_otdela.json", "w", encoding="utf-8") as file:
            json.dump(save_zapiski_plan_otdela, file, ensure_ascii=False, indent=4)

    #построить сравнительную таблицу количества документов по каждому виду:
    def count_documents_by_type(self):
        counts = {}
        for td in self.type_document.values():
            counts[td.name] = 0
        for doc in self.document:
            td_name = self.type_document[doc.typeDocument_id].name
            counts[td_name] += 1

        return counts

    def save_json2(self):
        table= self.count_documents_by_type()
        with open("count_documents_by_type.json", "w", encoding="utf-8") as file:
            json.dump(table, file, ensure_ascii=False, indent=4)
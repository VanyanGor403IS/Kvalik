from logic_cancelyariy import Cancelyariy

def main():
    can= Cancelyariy()
    can.load_typeDocument()
    can.load_otdel()
    can.load_document()
    can.save_json()
    can.save_json2()
if __name__ == '__main__':
    main()
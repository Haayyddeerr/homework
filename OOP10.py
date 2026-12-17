class Tickets:
    total=0
    def __init__(self,name):
        self.name=name
        Tickets.total+=1

    @classmethod
    def from_text(cls,text):
        return cls(text.strip())

    @staticmethod
    def valid_name(text):
        return text.strip()!= ""

ticket1=Tickets("John")
ticket2=Tickets.from_text("   Mia    ")
print(ticket1.name)
print(ticket2.name)
print(Tickets.valid_name("Alex"))
print(Tickets.valid_name("    "))
print(Tickets.total)

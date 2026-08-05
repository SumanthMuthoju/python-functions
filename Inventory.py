class Inventory:
    def __init__(self):
        self.items=[]
    def add(self,items:list):
        self.items.extend(items)
    def __str__(self):
        return f"items:{self.items} in total:{len(self.items)}"
    def __repr__(self):
        return f"{len(self.items)}"
i1=Inventory()
i2=Inventory()
i3=Inventory()
i1.add(["Milk","Cake"])
i2.add(["Bread","Sprite","Basmathi Rice"])
i3.add(["Rice","Diet coke","Kiwi"])
print(i1)
print(i2)
print(i3)
class Product:
    base_tax_rate=4
    def __init__(self,name,base_price):
        self.mane=name
        self.base_price=base_price
    def final_price(self):
        if self.valid(self.base_price):
            k=self.base_price+(self.base_price*Product.base_tax_rate)/100
            return k
    @classmethod
    def update(cls,nbt):
        cls.base_tax_rate=nbt
    @staticmethod
    def valid(price):
        if price>500:
            return True
        else:
            return False
p1=Product("P1",100)
print(Product.valid(100))
p2=Product("P2",600)
print(Product.valid(600))
p3=Product("P3",500)
print(Product.valid(500))


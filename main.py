from dataclasses import dataclass


import pandas as pd


from functools import reduce

df=pd.read_excel("session6_homework_inventory.xlsx")

data_list=df.to_dict(orient="records")




@dataclass(order=True)
class InventoryItem:
    name: str
    qty: int
    price: float

    def __post_init__(self):
        if self.qty<=0 or self.price<=0:
            raise ValueError("Quantity and price must be greater than zero")



class Warehouse:
    __slots__ = ("__items",)

    def __init__(self):
        self.__items: dict[str, InventoryItem] = {}  #bu kodda bu, parametrsiz custom constructor-dur

    def add_all(self, item: InventoryItem):
        self.__items[item.name] = item

    def add_item(self, item: InventoryItem):
        if item.name in self.__items:
            self.__items[item.name].qty += item.qty
        else:
            self.__items[item.name] = item

    def remove_item(self, name: str):
        if name in self.__items:
            del self.__items[name]

    def total_value(self):
        return reduce(lambda x, y: x + y.qty * y.price, self.__items.values(), 0)

    @property
    def items(self):   # read-only
        return self.__items



    @staticmethod

    def excel_to_csv(path):
        read_file = pd.read_excel(path)

        read_file.to_csv("Test.csv", index=None, header=True)

        return read_file

    @classmethod
    def from_csv(cls,path):

        df=pd.read_csv(path)

        data_list = df.to_dict(orient="records")


        warehouse=cls()
        for inv_item in data_list:
            warehouse.add_all(InventoryItem(**inv_item))
        return warehouse


w1 = Warehouse()

for inv_item in data_list:
    w1.add_all(InventoryItem(**inv_item))

w1.add_item(InventoryItem(name="Mouse", qty=1, price=100))
print(w1.items)

w1.remove_item(name="Mouse")
print(w1.items)

print(w1.total_value())

w2 = Warehouse.excel_to_csv("session6_homework_inventory.xlsx")

w3=Warehouse.from_csv("Test.csv")

print(w3.items)


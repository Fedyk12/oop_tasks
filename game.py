from string import*
class Item:
    def __init__(self,item_id,name,weight):
        self.item_id = item_id
        self.name = name
        self.validate_weight(weight)
        self.weight = weight

    @staticmethod
    def validate_weight(weight):
        if not(isinstance(weight,(int,float))) or weight <= 0:
            raise ValueError('Вес должен быть положительным числом')


class Inventory:
    def __init__(self,capacity):
        if not(isinstance(capacity,(int,float))) or capacity <= 0:
            raise ValueError('Вместимость должна быть положительным числом')
        self._capacity = capacity
        self.items = []

    @property
    def capacity(self):
        return self._capacity

    def add(self,item):
        if self.total_weight + item.weight > self.capacity:
            raise ValueError(f'Нельзя добавить предмет {item},в инвентарь не сможет поместиться')
        for item_1 in self.items:
            if item_1.item_id == item.item_id:
                raise ValueError(f'Нельзя добавить предмет с id : {item.item_id},он уже есть в инвентаре')
        self.items.append(item)
        return self.items
    @property
    def total_weight(self):
        total_weight = 0
        if self.items:
            for item in self.items:
                total_weight += item.weight
        return total_weight

    def remove(self,item_id):
        for item in self.items[:]:
            if item.item_id == item_id:
                self.items.remove(item)
                return item
        raise ValueError(f'Предмета с {item_id} id не найдено')

class Hero:
    def __init__(self,name,capacity):
        self.name = name
        self.capacity = capacity
        self.inventory = Inventory(capacity)

    def pick_up(self,item):
        self.inventory.add(item)

    def drop(self,item_id):
        self.inventory.remove(item_id)


hero = Hero("Следопыт", 10)
rope = Item("I1", "Верёвка", 3)
hero.pick_up(rope)
print(hero.inventory.total_weight)
dropped_item = hero.drop("I1") # возвращает объект класса Item
print(hero.inventory.total_weight)










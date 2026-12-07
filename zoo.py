from string import ascii_letters
class Animal:
    def __init__(self,name,age):
        self.validate_name(name)
        self.validate_age(age)
        self.name = name
        self.age = age

    @staticmethod
    def validate_age(age):
        if not(age >= 0 and type(age) == int):
            raise ValueError('Возраст должен быть целым неотрицательным числом')

    @staticmethod
    def validate_name(name):
        rus = 'йцукенгшщзхъфывапролджэячсмитьбюё'
        rus_upper = rus.upper()
        letters = ascii_letters + rus + rus_upper
        for s in range(len(str(name))):
            if str(name)[s] not in letters:
                raise NameError('Имя должно состоять только из букв')
    @classmethod
    def speak(cls):
        sound_Animal = 'Звук животного'
        return sound_Animal

class Cat(Animal):
    def __init__(self,name,age,color):
        super().__init__(name,age)
        self.color = color

    def speak(self):
        sound_Cat = 'Мяу'
        return sound_Cat

class Dog(Animal):
    def __init__(self,name,age,breed):
        super().__init__(name,age)
        self.breed = breed

    def speak(self):
        sound_Dog = 'Гав'
        return sound_Dog

class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self,animal):
        self.animals.append(animal)

    def voices(self):
        return [animal.speak() for animal in self.animals]

zoo = Zoo()
zoo.add_animal(Cat("Мурка", 2, "рыжий"))
zoo.add_animal(Dog("Шарик", 4, "дворняга"))
zoo.add_animal(Dog("Барбос", 1, "овчарка"))
zoo.add_animal(Dog("Снежок", 5, "белый"))
print(zoo.voices())



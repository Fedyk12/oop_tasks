class Record:
    def __init__(self,name,time):
        self.name = name
        if not(isinstance(time,int)) or time <= 0:
            raise ValueError('Время должно быть целым положительным числом')
        self.time = time

    def description(self):
        return f'Название записи : {self.name}, длительность записи : {self.time} секунд'

class Song(Record):
    def __init__(self,name,time,singer):
        super().__init__(name,time)
        if not singer:
            raise ValueError('Исполнитель не может быть пустым')
        self.singer = singer
    def description(self):
        return f'Название песни {self.name},длительность песни : {self.time} секунд'

class Podcast(Record):
    def __init__(self,name,time,human):
        super().__init__(name,time)
        if not human:
            raise ValueError('Ведущий не может быть пустым')
        self.human = human
    def description(self):
        return f'Название подкаста {self.name},длительность подкаста : {self.time} секунд'

class Player:
    def __init__(self,name):
        self.records = []
        self._volume = 30

    def add_record(self,record):
        self.records.append(record)
        return record

    def summary_time(self):
        return sum([record.time for record in self.records])

    @property
    def volume(self):
        return self._volume






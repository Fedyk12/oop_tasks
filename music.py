class Record:
    def __init__(self,name,time):
        self.name = name
        if not(isinstance(time,int)) or time <= 0:
            raise ValueError('Время должно быть целым положительным числом')
        self.time = time

class Song(Record):
    def __init__(self,name,time,singer):
        super().__init__(name,time)
        if not singer:
            raise ValueError('Исполнитель не может быть пустым')
        self.singer = singer

class Podcast(Record):
    def __init__(self,name,time,human):
        super().__init__(name,time)
        if not human:
            raise ValueError('Ведущий не может быть пустым')
        self.human = human

class Player:
    def __init__(self,name):
        self.summ = 0
        self.songs = []
        self.song = Song(name)
        self.podcast = Podcast(name)

    def add_record(self,record):
        self.songs.append(record)

    def summary_time(self):
        return sum([record.time for record in self.songs])

    def play(self):
        return f'Сейчас играет {self.}'






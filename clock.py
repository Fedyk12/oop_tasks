from string import*
class Clock:
    def __init__(self,hours,minutes):
        self.valid_hours(hours)
        self.valid_minutes(minutes)
        self.is_valid(hours,minutes)
        self.hours = hours
        self.minutes = minutes

    @staticmethod
    def valid_hours(hours):
        if hours not in range(0,24):
            raise ValueError('Часы  должны быть целым числом в диапазоне [0,23]')

    @staticmethod
    def valid_minutes(minutes):
        if minutes not in range(0,60):
            raise ValueError('Минуты должны быть целым числом в диапазоне [0,59]')

    @staticmethod
    def is_valid(hours,minutes):
        return minutes in range(0,60) and hours in range(0,24)

    def add_minutes(self,amount):
        if amount >= 0 and type(amount) == int:
            if self.minutes + amount >=60:
                self.minutes = self.minutes + amount - 60
                self.hours += 1
                if self.hours == 24:
                    self.hours = 00
            else:
                self.minutes += amount
        else:
            raise ValueError('Добавленные минуты должны быть целыми и неотрицательными')

    def to_string(self):
        return f'{(2-len(str(int(self.hours)))) * '0' + str(self.hours)}:{(2-len(str(int(self.minutes)))) * '0' + str(self.minutes)}'


time = Clock(23,40)
print(Clock.is_valid(0,0))
time.add_minutes(12)
print(time.to_string())


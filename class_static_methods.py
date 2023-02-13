from datetime import date


# example 1
class Date:
    def __init__(self, day=0, month=0, year=0):
        self.day = day
        self.month = month
        self.year = year

    def __str__(self) -> str:
        return str(self.day) + "/" + str(self.month) + "/" + str(self.year)

    @classmethod
    def from_string(cls, date_as_string):
        day, month, year = map(int, date_as_string.split("-"))
        date1 = cls(day, month, year)
        return date1

    @staticmethod
    def is_date_valid(date_as_string):
        day, month, year = map(int, date_as_string.split("-"))
        return day <= 31 and month <= 12 and year <= 3999


date2 = Date.from_string("11-09-2012")
is_date = Date.is_date_valid("11-09-2012")
print("Date = ", date2, " is valid? ", is_date)


###################################################################################
# example 2 with inheritance
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @staticmethod
    def fromFathersAge(name, fatherAge, fatherPersonAgeDiff):
        return Person(name, date.today().year - fatherAge + fatherPersonAgeDiff)

    @classmethod
    def fromBirthYear(cls, name, birthYear):
        return cls(name, date.today().year - birthYear)

    def display(self):
        print(self.name + "'s age is: " + str(self.age))


class Man(Person):
    sex = "Male"


man = Man.fromBirthYear("John", 1985)
print(isinstance(man, Man))

man1 = Man.fromFathersAge("John", 1965, 20)
print(isinstance(man1, Man))

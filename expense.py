from abc import ABC, abstractmethod

class Record(ABC):

    def __init__(self,amount,date):
        self.__amount = amount
        self.__date = date

    def get_amount(self):
        return self.__amount

    def set_amount(self,new_amount):
        self.__amount = new_amount

    def get_date(self):
        return self.__date

    def set_date(self,new_date):
        self.__date = new_date

    @abstractmethod
    def show_record(self):
        pass


class Expense(Record):

    def __init__(self,category,amount,date):
        self._category = category
        super().__init__(amount,date)
    
    def show_record(self):
        print(f"{self.get_category()}, {self.get_amount()}, {self.get_date()}")
    
    def get_category(self):
        return self._category
    
    def set_category(self,new_category):
        self._category = new_category

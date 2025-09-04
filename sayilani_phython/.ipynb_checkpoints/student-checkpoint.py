class student():
    def __init__(self,roll,name,course,gender,email):
        self._roll = roll
        self._name = name
        self.course = course
        self.gender = gender
        self.email = email



    def attend_class(self):
        print(f'{self.name} is attending class')
    def apper_exame(self):
        print(f'{self.name} {self.roll} is appear in exame')
    def result(self):
        print(f'{self.name} is pass in exame')



    def get_name(self):
        return self._name
    def set_name(self,new_name):
        self._name = new_name

    def get_roll(self):
        return self._roll
    def set_roll(self,new_roll):
        self._roll = new_roll

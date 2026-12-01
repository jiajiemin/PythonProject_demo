
class Student(object):
    def __init__(self, name, gender, tel, age, info):
        self.name = name
        self.age = age
        self.gender = gender
        self.tel = tel
        self.info = info

    def __str__(self):
        return f'{self.name},{self.gender},{self.tel},{self.age},{self.info}'

    @staticmethod
    def generate(stu_srt: str):
        arr = stu_srt.split(',')
        return Student(arr[0], arr[1], arr[2], arr[3], arr[4])


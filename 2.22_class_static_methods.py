
class College:
    name = "Paavai Engineering College"

    @classmethod
    def college_name(cls):
        print(cls.name)

    @staticmethod
    def admission():
        print("Admissions Open")

College.college_name()
College.admission()

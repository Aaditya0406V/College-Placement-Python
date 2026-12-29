class Student:
    @staticmethod 
    def get_personal_detail(firstname,lastname):
        print("Your personal detail = ",firstname,lastname)
    @staticmethod
    def contact_detail(mobile_no,roll_no):
        print("Your contact info = ",mobile_no,roll_no)

Student.get_personal_detail("Aaditya","Vidhale")
Student.contact_detail(9637718733, 426 )
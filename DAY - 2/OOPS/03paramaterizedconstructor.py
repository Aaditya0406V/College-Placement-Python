class HOD:
    def __init__(self,name,mobile_no,email_id):
        self.name = name
        self.mobile = mobile_no
        self.email = email_id

    def show(self):
        print('name = ',self.name)
        print('mail = ',self.email)
        print('mobile = ',self.mobile)
obj = HOD("Aaditya",9637718733,"aadityavidhale04@gmail.com")
obj.show()
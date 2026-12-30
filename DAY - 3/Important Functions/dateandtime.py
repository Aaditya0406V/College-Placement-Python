import datetime
date = datetime.datetime.now()
print(date)
print("Its now :{:%d/%m/%Y %H:%M:%S}".format(date))
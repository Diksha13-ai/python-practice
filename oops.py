class Emp:
    langu = "Java"
    salary = 1200000

    @staticmethod
    def greet():
        print("Good morning ")

    def getInfo (self):
        print(f"The salary {self.salary} \n Language is {self.langu}")

    def __init__(self):
        print("Init method call")
    
a= Emp()
a.name ="Diksha"
a.getInfo()
a.greet()
print(a.name )



class programmer:
    name =""
    company =""
    sal=0

    def setdata(self,name , company , sal):
      self.  name = name 
      self .company = company 
      self.sal = sal 


    def getdata(self):
        print(f"The name {self.name} \n Company = {self.company} \n The Salary = {self.sal}")

a = programmer()
a.setdata("Diksha" , "Microsoft" , 120302)
a.getdata()
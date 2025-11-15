
class Vaccine:
    def __init__(self, v_name, country, interval):
        self.v_name = v_name
        self.made_in = country
        self.p_interval = interval
        
class Person:
    def __init__(self, p_name, p_age, profession="General Citizen"):
        self.p_name = p_name
        self.p_age = p_age
        self.profession = profession
        self.vac = ""
        self.first_dose = False
        self.sec_dose = False
        
    def pushVaccine(self, vac_name, dose = "1st Dose"):
        if dose == "1st Dose":
            if self.p_age >= 25 or self.profession == "Student":
                self.vac = vac_name # storing object of vaccine/memory location
                self.first_dose = True
                print(f"1st dose done for {self.p_name}")
                
            else:
                print(f"Sorry {self.p_name}, Minimum age for taking vaccines is 25 years now")
        else:
            if self.vac.v_name != vac_name.v_name:
                print(f"Sorry {self.p_name}, you can’t take 2 different vaccines")
            elif self.first_dose == True:
                self.sec_dose = True
                print(f"2nd dose done for {self.p_name}")
        
    def showDetail(self):
        print(f"Name: {self.p_name} Age: {self.p_age} Type: {self.profession}")
        print(f"Vaccine name: {self.vac.v_name}")
        if self.sec_dose == True:
            print("1st dose: given")
            print("2nd dose: given")
        elif self.first_dose == True:
            print("1st dose: given")
            print(f"2nd dose: Please come after, {self.vac.p_interval} days.")
            
        

#=======================
astra = Vaccine("AstraZeneca", "UK", 60)
modr = Vaccine("Moderna", "UK", 30)
sin = Vaccine("Sinopharm", "China", 30)
p1 = Person("Bob", 21, "Student")
print("===================================")
p1.pushVaccine(astra)
print("===================================")
p1.showDetail()
print("===================================")
p1.pushVaccine(sin, "2nd Dose")
print("===================================")
p1.pushVaccine(astra, "2nd Dose")
print("===================================")
p1.showDetail()
print("===================================")
p2 = Person("Carol", 23, "Actor")
print("===================================")
p2.pushVaccine(sin)
print("===================================")
p3 = Person("David", 34)
print("===================================")
p3.pushVaccine(modr)
print("===================================")
p3.showDetail()
print("===================================")
p3.pushVaccine(modr, "2nd Dose")


        
        
    
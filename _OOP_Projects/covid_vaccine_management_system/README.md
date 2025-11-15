

Design the Vaccine and Person class so that the following expected output is generated.
[N.B: Students will get vaccines on a priority basis. So, age for students doesn’t matter]


Driver Code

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




Output
 ==============================
 1st dose done for Bob
 ==============================
 Name: Bob Age: 21 Type: Student
 Vaccine name: AstraZeneca
 1st dose: Given
 2nd dose: Please come after 60 days
 ==============================
 Sorry Bob, you can’t take 2 different vaccines
 ==============================
 2nd dose done for Bob
 ==============================
 Name: Bob Age: 21 Type: Student
 Vaccine name: AstraZeneca
 1st dose: Given
 2nd dose: Given
 ==============================
 Sorry Carol, Minimum age for taking vaccines is 25 years now.
 ==============================
 1st dose done for David
 ==============================
 Name: David Age: 34 Type: General Citizen
 Vaccine name: Moderna
 1st dose: Given
 2nd dose: Please come after 30 days
 ==============================
 2nd dose done for David





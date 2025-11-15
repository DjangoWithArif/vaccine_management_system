
# Vaccine Management – Python OOP Project


This project is a simple Object-Oriented Programming (OOP) practice task using Python.
It includes two main classes ***Vaccine and Person*** designed to simulate a basic vaccine distribution system following certain rules.


**Project Objective**

Design the Vaccine and Person classes so that the given driver code generates the exact expected output.

Key conditions:
- Students receive vaccine on a priority basis, so their age does not matter.
- General citizens must be at least 25 years old to take vaccines.
- The 2nd dose must be the same vaccine as the 1st dose.
- Each vaccine requires a specific number of days before taking the 2nd dose.


## Driver Code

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
    

## Expected Output

```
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
```

### What You Learn from This Project

- How to design classes in Python
- How to simulate real-life situations using objects
- How to implement method-level logic
- How to handle multiple conditions
- How to structure clean object-oriented code


### Clone the Repository:
  ` git clone <your-repository-link> `

#======================================================================================#
# Activitie #2 (Part 1)
class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    #Actions
    def present(self):
        print('Hi my name is ',self.name,' and i am',self.age,' years old.')

p1 = Person("João",33)
p2 = Person("Maria",28)

print('\n')
p1.present()
p2.present()

#======================================================================================#
# Activitie #2 (Part 2)
class Person2:
    def __init__(self,name,age):
        self.__name = name
        self.__age = age
    #Actions
    def present(self):
        print('Hi my name is ',self.__name,' and i am',self.__age,' years old.')
    #Used to get the priate atribute
    def get_name(self):
        return self.__name
    def set_age(self,new_age):
        self.__age = new_age



p3 = Person2("João",33)
p4 = Person2("Maria",28)

p3.set_age(40)

print('\n')
p3.present()
p4.present()
print('Printing a private atribute using the function: ',p3.get_name())
#printing/setting the age outside the class would cause an error
#So i coulndt use print(p3.__name) here. I NEED to use the function created for it

#======================================================================================#
# Activitie #2 (Part 3)
class Student(Person2):
    def __init__(self,name,age,id):
        super().__init__(name,age)
        self.id = id
    #Functions
    def studentID(self):
        print("The student's id is ",self.id)
    def present(self):
        print("Hi, may name is ",super().get_name()," and my ID is ",self.id,".")

s1 = Student("Arthur",16,122345)

print('\n')
s1.studentID()
s1.present()

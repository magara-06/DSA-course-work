class Dog:
    def __init__(self, name,age):
        self.name = name
        self.age = age
    
    # defining the methods
    def bark(self):
        print(f"{self.name} says : 'woof' ")
        return f"{self.name} has barked"
        
dog1 = Dog("Bosco",20);
print(dog1.bark())
class Employee :
    
    salary = 400
    increment = 20 
    
    @property
    def salary_after_increment(self):
        return (self.salary + self.salary * (self.increment / 100)) 
    


e = Employee()
print(e.salary_after_increment)
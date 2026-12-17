"""
Section D: Inheritance

Employee is the parent class. RegularEmployee and ContractEmployee both
inherit empId / empName and their setters and getters from Employee.
"""


class Employee:
    """Parent class with employee id and employee name."""

    def __init__(self):
        self.empId = None
        self.empName = None

    def setEmpId(self, empId):
        self.empId = empId

    def getEmpId(self):
        return self.empId

    def setEmpName(self, empName):
        self.empName = empName

    def getEmpName(self):
        return self.empName


class RegularEmployee(Employee):
    """Child class of Employee with salary and bonus."""

    def __init__(self):
        super().__init__()   # set up empId and empName from Employee
        self.salary = None
        self.bonus = None

    def setSalary(self, salary):
        self.salary = salary

    def getSalary(self):
        return self.salary

    def setBonus(self, bonus):
        self.bonus = bonus

    def getBonus(self):
        return self.bonus


class ContractEmployee(Employee):
    """Child class of Employee with pay per hour and contract period."""

    def __init__(self):
        super().__init__()   # set up empId and empName from Employee
        self.payPerHour = None
        self.contractPeriod = None

    def setPayPerHour(self, payPerHour):
        self.payPerHour = payPerHour

    def getPayPerHour(self):
        return self.payPerHour

    def setContractPeriod(self, contractPeriod):
        self.contractPeriod = contractPeriod

    def getContractPeriod(self):
        return self.contractPeriod


# Create a RegularEmployee object and set its values
regular = RegularEmployee()
regular.setEmpId(101)
regular.setEmpName("Amit")
regular.setSalary(60000)
regular.setBonus(5000)

# Create a ContractEmployee object and set its values
contract = ContractEmployee()
contract.setEmpId(201)
contract.setEmpName("Priya")
contract.setPayPerHour(500)
contract.setContractPeriod("12 months")

# Display details using the getter methods
print("Regular Employee Details")
print("------------------------")
print("Employee ID   :", regular.getEmpId())
print("Employee Name :", regular.getEmpName())
print("Salary        :", regular.getSalary())
print("Bonus         :", regular.getBonus())

print()
print("Contract Employee Details")
print("-------------------------")
print("Employee ID     :", contract.getEmpId())
print("Employee Name   :", contract.getEmpName())
print("Pay Per Hour    :", contract.getPayPerHour())
print("Contract Period :", contract.getContractPeriod())

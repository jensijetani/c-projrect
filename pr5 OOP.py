
class PersonA:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __str__(self):
        cls = "PersonA"
        return "{}(name={}, age={})".format(cls, self.name, self.age)

class EmployeeA(PersonA):
    def __init__(self, name, age, code="", pay=0.0):
        super().__init__(name, age)
        self.__tag = str(code)
        self.__salary = float(pay)

    # encapsulation
    def get_id(self): return self.__tag
    def set_id(self, new_code): self.__tag = str(new_code)
    def get_pay(self): return self.__salary
    def set_pay(self, value):
        value = float(value)
        if value < 0: print("Invalid pay")
        else: self.__salary = value

    # 'overloading' via alternative constructors
    @classmethod
    def from_min(cls, name, age, code):
        return cls(name, age, code, 0.0)
    @classmethod
    def from_record(cls, d):
        return cls(d.get("name",""), d.get("age",0), d.get("employee_id",""), d.get("salary",0))

    def __str__(self):
        return "EmployeeA(name={}, age={}, code={}, pay=${})".format(self.name, self.age, self.__tag, self.__salary)
    # comparison operators -> pay based
    def __eq__(self, other): return isinstance(other, EmployeeA) and self.get_pay() == other.get_pay()
    def __lt__(self, other): return isinstance(other, EmployeeA) and self.get_pay() < other.get_pay()
    def __gt__(self, other): return isinstance(other, EmployeeA) and self.get_pay() > other.get_pay()

    def details(self): print(self)

class ManagerA(EmployeeA):
    def __init__(self, name, age, code, pay, dept):
        super().__init__(name, age, code, pay)
        self.dept = dept
    def details(self):
        print(super().__str__() + " | department: " + str(self.dept))

class DeveloperA(EmployeeA):
    def __init__(self, name, age, code, pay, lang):
        super().__init__(name, age, code, pay)
        self.lang = lang
    def details(self):
        print(super().__str__() + " | programming language: " + str(self.lang))

print("check:", issubclass(ManagerA, EmployeeA), issubclass(DeveloperA, EmployeeA))

humans = []
emp_index = {}

def banner():
    print("\n--- HR MiniApp ---")
    print("1) New PersonA")
    print("2) New EmployeeA")
    print("3) New ManagerA")
    print("4) New DeveloperA")
    print("5) Show")
    print("6) Compare Pay")
    print("7) Exit")

while True:
    banner()
    pick = input("Choose: ").strip()
    if pick == "1":
        nm = input("Name: "); ag = int(input("Age: "))
        humans.append(PersonA(nm, ag))
        print("saved")
    elif pick == "2":
        nm = input("Name: "); ag = int(input("Age: "))
        cd = input("Employee ID: "); py = float(input("Salary: "))
        e = EmployeeA(nm, ag, cd, py); emp_index[e.get_id()] = e; print("ok")
    elif pick == "3":
        nm = input("Name: "); ag = int(input("Age: "))
        cd = input("Employee ID: "); py = float(input("Salary: ")); dp = input("Department: ")
        m = ManagerA(nm, ag, cd, py, dp); emp_index[m.get_id()] = m; print("ok")
    elif pick == "4":
        nm = input("Name: "); ag = int(input("Age: "))
        cd = input("Employee ID: "); py = float(input("Salary: ")); lg = input("Programming Language: ")
        d = DeveloperA(nm, ag, cd, py, lg); emp_index[d.get_id()] = d; print("ok")
    elif pick == "5":
        print("a) PersonAs  b) EmployeeA by id  c) all EmployeeA")
        sub = input("-> ").strip().lower()
        if sub == "a":
            if not humans: print("none")
            for i, p in enumerate(humans, 1): print(i, p)
        elif sub == "b":
            key = input("id: "); obj = emp_index.get(key)
            if obj: obj.details()
            else: print("not found")
        else:
            if not emp_index: print("empty")
            for v in emp_index.values(): v.details()
    elif pick == "6":
        a = input("id1: "); b = input("id2: ")
        x = emp_index.get(a); y = emp_index.get(b)
        if not x or not y: print("missing")
        else:
            if x == y: print("same pay")
            elif x > y: print(a, "earns more than", b)
            else: print(a, "earns less than", b)
    elif pick == "7":
        print("bye"); break
    else:
        print("wrong")

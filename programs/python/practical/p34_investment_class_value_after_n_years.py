# Program 34: Investment class: value after n years
class Investment:
    def __init__(self, principal, interest):
        self.principal = principal
        self.interest = interest

    def value_after(self, n):
        return self.principal * (1 + self.interest) ** n

inv = Investment(1000, 0.08)
print("Value after 2 years:", inv.value_after(2))

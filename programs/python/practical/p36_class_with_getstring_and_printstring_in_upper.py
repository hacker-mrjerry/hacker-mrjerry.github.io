# Program 36: Class with getString() and printString() in uppercase
class StringHolder:
    def getString(self):
        self.text = input("Enter a string: ")

    def printString(self):
        print(self.text.upper())

s = StringHolder()
s.getString()
s.printString()

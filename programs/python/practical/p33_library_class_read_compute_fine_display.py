# Program 33: Library class: read, compute fine, display
class Library:
    def read(self):
        self.accession = input("Accession number: ")
        self.title = input("Title: ")
        self.author = input("Author: ")
        self.publisher = input("Publisher: ")

    def compute(self):
        days = int(input("Days overdue: "))
        self.fine = days * 5

    def display(self):
        print("Accession:", self.accession)
        print("Title:", self.title)
        print("Author:", self.author)
        print("Publisher:", self.publisher)
        print("Fine: Rs.", self.fine)

book = Library()
book.read()
book.compute()
book.display()

class Publication:

    total_Publications = 0

    def __init__(self, name, type):
        Publication.total_Publications = Publication.total_Publications + 1
        self.name = name
        self.type = type

    def print_information(self):
        print(f"{self.type}: {self.name}")

class Book(Publication):

    def __init__(self, name, type, author, pages):
        self.author = author
        self.pages = pages
        super().__init__(name, type)

    def print_information(self):
        super().print_information()
        print(f"Written by: {self.author}\nPages: {self.pages}")


Publications = []
Publications.append(Book("Donald Duck", "Magazine", "Chief Editor Aki Hyyppä", "Not Mentioned"))
Publications.append(Book("Compartment No. 6", "Book", "Author Rosa Liksom", 192))


for e in Publications:
    e.print_information()
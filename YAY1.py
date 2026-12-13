class IOString:
    def __init__(self):
        self.str1 = ""
    def get_String(self):
        self.str1 = input("Enter a string: ")
    def print_String(self):
        print("Result is:", self.str1.upper())

str_obj = IOString()
str_obj.get_String()
str_obj.print_String()
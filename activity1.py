class IOString:
    def __init__(self):
        self.str1 = ""
    
    def get_String(self):
        self.str1 = input("\nEnter a string: ")
    
    def print_String(self):
        print("Result is:", self.str1.upper(), "\n")

str = IOString()
str.get_String()
str.print_String()
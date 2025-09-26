class Employee:
    def __init__(self):
        print("\nEmployee created")
    
    def __del__(self):
        print("Destructor called\n")

def create_obj():
    print("Making Object...")
    obj = Employee()
    print("function end...")
    return obj


print("\nCalling 'create_obj()' function:")
obj = create_obj()
print("\nProgram End...")
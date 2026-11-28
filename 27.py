# Decorators program
def announcement(func):
    def wrapper():
        print("Program is starting")
        func()
        print("Program has finished")
    return wrapper


@announcement
def show_marks():
    print("Marks: 85")


show_marks()

# Task own


My_list = ["ibrahim", "mohamed", "Ahmed", "Goon"]


def remove_from_list():
    remove = input(f"Enter your the name taht want to Delete from {My_list} ")

    if remove == "ibrahim":
        My_list.remove("ibrahim")
        print(My_list)

    elif remove == "mohamed":
        My_list.remove("mohamed")
        print(My_list)

    elif remove == "Ahmed":
        My_list.remove("Ahmed")
        print(My_list)

    elif remove == "Goon":
        My_list.remove("Goon")
        print(My_list)

    else:
        print("This tha name Not in list")
        print(f"this is list {My_list}")


remove_from_list()


# Task tow


def calculate_factorial():
    num = int(input("Enter your the number positive: "))
    result = 1
    for i in range(1, num + 1):
        result *= i
    print(f"the factor of {num} is {result}")


calculate_factorial()
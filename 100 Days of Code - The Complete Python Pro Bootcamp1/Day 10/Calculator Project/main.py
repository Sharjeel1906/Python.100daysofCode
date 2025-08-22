def add(n1, n2):
    return n1 + n2

def subtract(n1,n2):
    return n1 - n2

def multiply(n1,n2):
    return n1*n2

def divide(n1,n2):
    return n1/n2

function_dict = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}
# print(function_dict["*"](4,8))
def calculator():
    from art import logo
    print(logo)
    should_accumulate = True
    f_number = float(input("Please entre first number ="))
    while should_accumulate:
        operation = input("Please choose operator from following operators.\n+\n-\n*\n/\n")
        s_number = float(input("Please type second number ="))
        output = function_dict[operation](f_number,s_number)
        print(f"{f_number} {operation} {s_number} = {output}")
        choice = input(f"Do you wants to continue with {output} ")
        if choice == "yes":
            f_number = output
        else:
             should_accumulate = False
             print("\n" * 25)
             calculator()

calculator()
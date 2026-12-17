# Korrekturen von TNKR

def add_numbers(a, b):
    """
    Adds two numbers and returns the result.
    """
    return a + b

def main():
    """
    Entry point of the script.
    """
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))

    result = add_numbers(num1, num2)
    print("The sum is: {}".format(result))

if __name__ == "__main__":
    main()

def noncompliant():
    ls = [1, 2, 3]
    return ls[-1]



def test_values(a, b):
    # If you mean to test "a" and use "b" as an error message
    assert a, b

    # If you mean to test the values of "a" and "b"
    assert a and b

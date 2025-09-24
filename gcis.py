
n=int(input('Enter a number: '))
def odd_even(i):
    """To check whether the number is odd or even"""
    if i%2==0: #This checks if the number is divisible by 2
        print('Even')
    else:
        print('Odd') #When not divisible this part of program is printed
def positive_negative(i):
    """To check if the number is positive or negative"""
    if i>0: #Checks if number is less than 0
        print('Positive')
    elif i==0:
        print('Zero')
    else:
        print('Negative')
def square(i):
    """To print the square of the number"""
    print(i**2)
def cube(i):
    """To print the cube of the number"""
    print(i**3)
def main():
    """Runs all functions in one go."""
    odd_even(n)
    positive_negative(n)
    square(n)
    cube(n)
main()
#Runs all the functions in one go
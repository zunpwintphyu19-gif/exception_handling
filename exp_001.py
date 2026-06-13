a = 0
b = 10
print("A value is :", a)
print("B value is :", b)
try:
    num = b / a   #ZeroDivisionError: division by zero
    #print("The result of division is :", num)
except ZeroDivisionError:
    #finally
    #else
    print("Error: Division by zero is not allowed.")

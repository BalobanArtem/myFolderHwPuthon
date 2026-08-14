import test
# print(test.say_greeting("Pahan"))

# FREEZING_POINT = 0
# BOILING_POINT = 100
# temperature = int(input())
# test.print_water_state(temperature)

var = input("Enter figure (rectangle, triangle, circle): ")
if var == "rectangle":
    print(test.area_restangle(4, 3))
elif var == "triangle":
    print(test.area_triangle(12, 3))
elif var == "circle":
    print(test.area_circle(5))
else:
    print("You enter wrong value: ", {var})
def main():
    
    print ("ET0735 (DevOps for AIot) - Lab 2 - Introduction to Python")
    display_main_menu()
    num_list = get_user_input()
    avg = calc_average(num_list)
    print ("average value: " + str(avg))
    max_val = find_min_max(num_list)[1]
    min_val = find_min_max(num_list)[0]
    print("max value: " + str(max_val))
    print("min value: " + str(min_val))
    sorted_list = sort_temperature(num_list)
    print("sorted list: " + str(sorted_list))
    median = calc_median_temperature(sorted_list)
    print("median value: " + str(median))


def calculate_bmi (height, weight):
    print ("Height = "+ str(height))
    print ("Weight = "+ str(weight))

    bmi = weight / (height * height)
    print ("BMI = "+ str(bmi))

    if (bmi < 18.5):
        print ("Underweight")
    elif (bmi >= 18.5 and bmi < 25):
        print ("Normal weight")
    else:
        print ("Overweight")

def display_main_menu():
    print("Enter some numbers seperated by commas (e.g. 5,67,32):")

def get_user_input():
    user_input = input()
    temp = user_input.split(',')
    num_list = []
    for x in temp:
        num_list.append(float(x))
    return num_list
    
def calc_average(z):
    x = sum(z) / len(z)
    return x
    
def find_min_max(z):
    min_temp = min(z)
    max_temp = max(z)
    return min_temp, max_temp

def sort_temperature(z):
    z.sort()
    return z

def calc_median_temperature(z):
    n = len(z)
    if n % 2 == 0:
        median = (z[n//2 - 1] + z[n//2]) / 2
    else:
        median = z[n//2]
    return median

main()

if (float):
    print("This is a float value")
else:    print("This is not a float value")
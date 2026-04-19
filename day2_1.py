INPUTADRESS = "inputs\\day2.txt"
TESTGOAL = 1222801 #Level 1 Goal
#INPUTADRESS = "inputs\\day2_test.txt"
#TESTGOAL = 2 #Level 1 Testgoal

import math


# Read input file & split input into left & right half
def read_input():
    with open(INPUTADRESS, 'r') as file:
        data = file.read().split('\n')
        input = []
        number = 0
        for line in data:
            if len(line) > 2:
                array = []
                for element in line:
                    if (element != " "):
                        array.append(int(element))
                input.append(array)
                number += 1
        return input, number


#check if decreasing
def check_direction(input, number):
    i = number - 1
    while (i >= 0):
        array = input[i]
        direction = give_direction(array[0],(array[1]))
        j = len(array) - 1
        k = 1
        while ( k < j):
            current_direction = give_direction(array[k],(array[k+1]))
            if(current_direction == 0 or direction == 0):
                k += 1
                continue
            if ((current_direction!=direction)):
                input.pop(i)
                i -= 1
                number -= 1
                break
            k+=1

        i -= 1
    return input, number


def give_direction(a, b):
    diff = a - b
    if (diff == 0):
        return 0
    if (diff > 0):
        return 1
    if (diff < 0):
        return -1
    
    






#check if abs(difference) > 3
def check_difference(input, number):
    i = number - 1
    while (i >= 0):
        array = input[i]
        j = len(array)-1
        k = 0
        while ( k < j):
            difference = abs(array[k]-array[k+1])
            if ((difference > 3)):
                input.pop(i)
                i -= 1
                number -= 1
                break
            k+=1

        i -= 1
    return input, number

# Main function
def main():
    input, number = read_input()
    print(input)
    print(number)
    print("-------------------------------ONE-DIRECTION---------------------")
    input, number = check_direction(input, number)
    print(input)
    print(number)
    print("-------------------------------DIFFERENCE---------------------")
    input, number = check_difference(input, number)
    print(input)
    print(number)

    sum = number
    print(f"Sum: {sum}")
    print(f"Sum: {TESTGOAL} (expected)")
    print(f"Difference: {sum - TESTGOAL}")
    

if __name__ == "__main__":
    main()
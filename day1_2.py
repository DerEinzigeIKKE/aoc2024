INPUTADRESS = "inputs\\day1.txt"
#TESTGOAL = 1222801 #Level 1 Goal
TESTGOAL = 22545250 #Level 2 Goal
#INPUTADRESS = "inputs\\day1_test.txt"
#TESTGOAL = 11 #Level 1 Testgoal
#TESTGOAL = 31 #Level 2 Goal

# Read input file & split input into left & right half
def read_input():
    with open(INPUTADRESS, 'r') as file:
        data = file.read().split('\n')
        input_left = []
        input_right = []
        for line in data:
            if len(line) > 2:
                left, right = line.split("   ")
                input_left.append(left)
                input_right.append(right)
        return input_left, input_right

#searches through input_right and returns the count of number
def counter(number, input:list):
    count = 0
    for i in range (0, len(input)):
        if (int(input[i]) == number):
            count += 1
    return count

#adds up (number_left * count(number_left, input_right))
def getSum(input, factor:list):
    sum = 0
    for i in range(0, len(input)):
        number = int(input[i])
        multiplier = counter(number, factor)
        adder = number * multiplier
        sum += adder
    return sum

# Main function
def main():
    left, right = read_input()
    #sort both inputhalfs in ascending order
    left.sort(reverse=False)
    right.sort(reverse=False)

    sum = getSum(left, right)
    print(counter)
    print(f"Sum: {sum}")
    print(f"Sum: {TESTGOAL} (expected)")
    print(f"Difference: {sum - TESTGOAL}")
    

if __name__ == "__main__":
    main()
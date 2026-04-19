INPUTADRESS = "inputs\\day2.txt"
#TESTGOAL = 0 #Level 1 Goal
#TESTGOAL = 0 #Level 2 Goal
INPUTADRESS = "inputs\\day2_test.txt"
TESTGOAL = 2 #Level 1 Testgoal
#TESTGOAL = 0 #Level 2 Goal

# Read input file & split input into left & right half
def read_input():
    with open(INPUTADRESS, 'r') as file:
        data = file.read().split('\n')
        input = []
        for line in data:
            if len(line) > 2:
                input.append(line)
        return input

#

#
def getSum():
    sum = 0
    return sum

# Main function
def main():
    input = read_input()
    sum = getSum()
    print(input)
    print(f"Sum: {sum}")
    print(f"Sum: {TESTGOAL} (expected)")
    print(f"Difference: {sum - TESTGOAL}")
    

if __name__ == "__main__":
    main()
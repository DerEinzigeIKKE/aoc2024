INPUTADRESS = "inputs\\day1.txt"
TESTGOAL = 1222801 #Level 1 Goal
#INPUTADRESS = "inputs\\day1_test.txt"
#TESTGOAL = 11 #Level 1 Testgoal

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

#get difference of both inputs from [0] to [len(input)]
def getDifference(input1, input2):
    difference = 0
    for i in range(0, len(input1)):
        x = int(input1[i])
        y = int(input2[i])
        diff = abs(x - y)
        difference += diff
    return difference

# Main function
def main():
    left, right = read_input()
    #sort both inputhalfs in ascending order
    left.sort(reverse=False)
    right.sort(reverse=False)
    """
    print("input_data1")
    print(left)
    print("input_data1")
    print(right)
    """

    sum = getDifference(left, right)
    
    print(f"Sum: {sum}")
    print(f"Sum: {TESTGOAL} (expected)")
    print(f"Difference: {sum - TESTGOAL}")
    

if __name__ == "__main__":
    main()
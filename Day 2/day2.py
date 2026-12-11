input = ""
string = "roygbvroygbv"

with open ("Day 2/input.txt", "r") as file:
    for char in file:
        input += char

def distance_finder(input):
    distance = 0
    distance += string.find(input[0])
    for i in range(len(input)):
        start_position = input[i]
        try:
            end_position = input[i+1]
        except: break
        start_index = string.find(start_position)
        end_index = string.find(end_position)
        if start_index >= end_index:
            end_index = string.find(end_position, end_index + 1)
        distance_traveled = end_index - start_index
        distance += distance_traveled
        print(i, repr(start_index), repr(end_index), repr(start_position), repr(end_position), repr(distance_traveled), repr(distance))

    return distance

def max_distance_potential(input):
    output = ""
    for i in range(len(input)):
        if input.find("r") >= 0:
            output += "r"
            input = input.replace("r", "", 1)
        elif input.find("v") >= 0:
            output += "v"
            input = input.replace("v", "", 1)
        elif input.find("b") >= 0:
            output += "b"
            input = input.replace("b", "", 1)
        elif input.find("g") >= 0:
            output += "g"
            input = input.replace("g", "", 1)
        elif input.find("y") >= 0:
            output += "y"
            input = input.replace("y", "", 1)
        elif input.find("o") >= 0:
            output += "o"
            input = input.replace("o", "", 1) 
        if len(input) == 0:
            return output

new_input = max_distance_potential(input)
print(new_input)
print(distance_finder(new_input))
        
# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens):
    # Outline (write your plan here first):
    # First ill use a for loop to iterate through the token list and find the operators 
    # and do the operations on the two numbers before it.Then I'll append  the result to 
    # the stack then return the last element in the stack which will be the final result 
    # of the operations.

    # TODO: `tokens` is a list of strings in Reverse Polish Notation - either an integer
    #   or one of the operators "+", "-", "*", "/". Evaluate it and return the integer
    #   result. Division should truncate toward zero (int(a / b)).
    #   Example: ["2","1","+","3","*"]  ->  9

    stack = []
    for token in tokens:
        if token in "+-*/":
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:  # token == "/"
                stack.append(int(a / b)) # truncate toward zero
        else:
            stack.append(int(token))
    return stack[0]

    pass



def decode_string(s):
    # Outline:
    # First ill use a stack to keep track of the numbers and the strings. When I encounter
    # a number, I'll push it onto the stack. When I encounter a letter, I'll build the
    # current string. When I encounter a closing bracket, I'll pop the number and the
    # string from the stack and repeat the string that many times, then push it back onto
    # the stack. At the end, I'll join all the strings in the stack to get the final result.

    # TODO: decode a string written with the rule k[encoded], meaning `encoded` repeated
    #   k times. The brackets can be nested.
    #   Example: "3[a2[c]]"  ->  "accaccacc"

    stack = []
    current_num = 0
    current_str = ""

    for char in s:
        if char.isdigit():
            current_num = current_num * 10 + int(char)
        elif char == "[":
            stack.append((current_str, current_num))
            current_str = ""
            current_num = 0
        elif char == "]":
            last_str, num = stack.pop()
            current_str = last_str + current_str * num
        else:
            current_str += char

    return current_str

    pass


def daily_temperatures(temps):
    # Outline:
    # First i'll use a stack to keep track of the indices of the temperatures. 
    # Then iterate through the list of temperatures, and for each temperature, 
    # i'll check if it's warmer than the temperature at the index on top of the stack. 
    # If it is, I'll pop the index from the stack and calculate the number of days until 
    # a warmer temperature. I'll continue this process until the stack is empty or I find a temperature that is not warmer. Finally, I'll return a list of the number of days until a warmer temperature for each day.
    # TODO: for each day, return how many days you'd wait for a WARMER temperature.
    #   Put 0 if no warmer day ever comes.
    #   Example: [73,74,75,71,69,72,76,73]  ->  [1,1,4,2,1,1,0,0]

    n = len(temps)
    answer = [0] * n

    stack = []
    for i in range(n):
        while stack and temps[i] > temps[stack[-1]]:
            index = stack.pop()
            answer[index] = i - index
        stack.append(i)
    return answer

    pass


def num_islands(grid):   # Part 4 - stretch (optional)
    # Outline:
    # First ill use a depth-first search (DFS) approach to explore the grid. 
    # I'll iterate through each cell in the grid, and when I find a "1" (land), 
    # I'll increment the island count and call a DFS function to mark all connected 
    # land cells as visited (change them to "0"). The DFS function will recursively 
    # visit all adjacent land cells (up, down, left, right) and mark them as visited. 
    # Finally, I'll return the total count of islands found.
    # TODO: `grid` is a list of equal-length strings of "1" (land) and "0" (water).
    #   Count the islands - groups of "1"s connected up/down/left/right (not diagonally).
    #   Example: ["11000","11000","00100","00011"]  ->  3

    pass

def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    # print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    pass

if __name__ == "__main__":
    main()

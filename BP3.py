def longest_ones(n):
    binary = bin(n)[2:]  # convert to binary
    
    max_count = 0
    current_count = 0
    
    for bit in binary:
        if bit == '1':
            current_count += 1
            max_count = max(max_count, current_count)
        else:
            current_count = 0
    
    return binary, max_count


# Input
num = int(input("Enter your number: "))

# Function call
binary, result = longest_ones(num)

# Output
print(f"Binary: {binary}")
print(f"Longest consecutive 1's length: {result}")
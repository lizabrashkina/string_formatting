def print_formatted(number): 
    width = len(format(number, 'b')) 
    for i in range(1, number+1): 
        binary_value = format(i, 'b') 
        hex_value = format(i, 'X') 
        octal_value = format(i, 'o') 
        print(f"{i:>{width}} " f"{octal_value:>{width}} " f"{hex_value:>{width}} " f"{binary_value:>{width}}") 
        
        
if __name__ == '__main__': 
    n = int(input()) 
    print_formatted(n)
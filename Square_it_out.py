def process_squares(start, end):
    even_squares = []
    odd_squares = []
    for num in range(start, end + 1):
        square = num ** 2
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
            
    print(f"Results for range {start} to {end}")
    print(f"Even Square Values: {even_squares}")
    print(f"Odd Square Values:{odd_squares}")

n1=int(input("Enter the start number of the range: "))
n2=int(input("Enter the end number of the range: "))
process_squares(n1, n2)

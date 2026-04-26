# opens the numbers file
numbers = open("numbers.txt", "r")

# writes the txt files
even = open("even.txt", "w")
odd = open("odd.txt", "w")

# split the parent file into two: even and odd
for line in numbers:
    nums = line.split()
    for num in nums:
        n = int(num)
        if n % 2 == 0:
            even.write(str(n) + "\n")
        else:
            odd.write(str(n) + "\n")

# closes all files
numbers.close()
even.close()
odd.close()
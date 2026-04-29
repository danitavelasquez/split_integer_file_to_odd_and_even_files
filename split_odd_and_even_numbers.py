# creates class
class NumberSeparator:
    def __init__(self):

        # writes the txt files
        self.input_file = "numbers.txt"
        self.even_file = "even.txt"
        self.odd_file = "odd.txt"

    # split numbers
    def separate_numbers(self):
        # opens input file
        numbers = open(self.input_file, "r")
        # opens output file
        even = open(self.even_file, "w")
        odd = open(self.odd_file, "w")
        # reads each line then split
        for line in numbers:
            nums = line.split()
            # split the parent file into two: even and odd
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

# creates object and runs
separator = NumberSeparator()
separator.separate_numbers()
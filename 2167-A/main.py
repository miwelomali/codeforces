def is_a_square(test_case):
    return len(set(test_case)) <= 1

def open_file(file_name: str):
    lines = []
    with open(file_name, mode="r", encoding="utf-8") as file: # Opens the file and close it when needed
        for line in file: # Each line of the file
            lines.append(line.strip())
    return lines

# Read a file line by line
def solution():
    lines = open_file("test-case.txt")
    for test_case in lines:
        if is_a_square(test_case.split()):
            print(f"The line: {test_case}: YES")
        else:
            print(f"The line: {test_case}: NO")


def main():
    solution()
if __name__ == "__main__":
    main()
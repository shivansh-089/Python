n=(input("Enter the number of inputs: "))
with open("numbers.txt", "w") as file:
    for i in range(int(n)):
        num=input("Enter a number: ")
        file.write(num + "\n")
with open("numbers.txt", "r") as file:
    numbers = []
    for line in file:
        numbers.append(int(line.strip()))

total = sum(numbers)

with open("results.log", "a") as log:
    log.write(f"Read {len(numbers)} numbers\n")
    log.write(f"Sum: {total}\n")
    log.write(f"Average: {total / len(numbers)}\n")
    log.write("Processing completed\n")
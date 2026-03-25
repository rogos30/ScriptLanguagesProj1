import time


def isdecimal(text):
    if len(text) == 0:
        return False
    for letter in text:
        if letter < '0' or letter > '9':
            return False
    return True


if __name__ == '__main__':

    n = 1

    data = []
    with open("input2.txt") as file:
        for line in file:
            data.append(line.rstrip('\n'))
    decimals = 0
    start = time.perf_counter()
    for _ in range(n):
        for text in data:
            if isdecimal(text):
                #print(f"{text} {isdecimal(text)}")
                decimals += 1
    end = time.perf_counter()
    with open("outputown.txt", "w") as file:
        for text in data:
            if isdecimal(text):
                file.write(text+'\n')

    print("decimals: ", decimals)
    print("time: ", end - start)

    decimals = 0
    start = time.perf_counter()
    for _ in range(n):
        for text in data:
            if text.isdecimal():
                #print(f"{text} {isdecimal(text)}")
                decimals += 1
    end = time.perf_counter()
    with open("outputog.txt", "w") as file:
        for text in data:
            if isdecimal(text):
                file.write(text+'\n')

    print("decimals: ", decimals)
    print("time: ", end - start)
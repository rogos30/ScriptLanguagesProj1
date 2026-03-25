import string
import random


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

def generateWord(length):
    characters = string.ascii_letters + '1234567890123456789012345678901234567890!@#$%^&*()-=_+{}[]\';:\"\\|,.<>/? '
    result = ""
    for _ in range(length):
        result += random.choice(characters)
    return result


def generateData(amount):
    data = []
    for i in range(amount):
        if i%1000 == 0:
            print (i)
        isRepeated = True
        while(isRepeated):
            length = random.randint(1, 70)
            word = generateWord(length)
            if word not in data:
                data.append(word)
                isRepeated = False
    return data


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    data = generateData(100000)
    print(data)
    with open("output.txt", "w") as txt_file:
        for line in data:
            txt_file.write(line + '\n')

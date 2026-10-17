import re


def solve(input_list):

    total_sum = 0
    pattern = r'(?=(one|two|three|four|five|six|seven|eight|nine|[1-9]))'
    conver = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5",
              "six": "6", "seven": "7", "eight": "8", "nine": "9"}

    for line in input_list:
        final = []
        matches = re.findall(pattern, line)

        for word in matches:
            if word in conver:
                final.append(conver[word])
            else:
                final.append(word)
        print(final)

        if len(matches) <= 0:
            total_sum += 0
        elif len(matches) >= 2:
            total_sum += int(str(final[0] + final[-1]))
        else:
            total_sum += int(str(final[0]))

    return total_sum

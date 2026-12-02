from collections import Counter


def main():
    # Part 1
    with open("input.txt", "r") as file:
        numbers = [int(line.strip()) for line in file if line.strip()]

    counts = Counter(numbers)
    print(counts.most_common(3))
    result_1 = counts.most_common(3)[0][0] * counts.most_common(3)[1][0] * counts.most_common(3)[2][0]
    print(result_1)

    # Part 2
    print(counts.most_common()[:-4:-1])
    result_2 = counts.most_common()[:-4:-1][0][0] * counts.most_common()[:-4:-1][1][0] * counts.most_common()[:-4:-1][2][0]
    print(result_2)

if __name__ == '__main__':
    main()
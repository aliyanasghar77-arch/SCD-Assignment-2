# example_complexity.py

def process_data(data):
    result = []
    for item in data:
        if item > 100:
            if item % 2 == 0:
                result.append(item / 2)
            else:
                result.append(item * 3)
        elif item > 50:
            if item % 5 == 0:
                result.append(item + 5)
            else:
                result.append(item - 1)
        else:
            result.append(0)
    return result


def calculate_score(values):
    score = 0
    for v in values:
        if v > 90:
            score += 10
        elif v > 70:
            score += 5
        elif v > 50:
            score += 3
        else:
            score += 1
    return score


def main():
    data = [30, 55, 102, 77, 160, 45]
    processed = process_data(data)
    score = calculate_score(processed)
    print("Processed:", processed)
    print("Final Score:", score)


if __name__ == "__main__":
    main()

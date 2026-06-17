def main():
    n_safe = 0
    with open('input', 'r') as file:
        for report in file:
            try:
                # Check each line, see if "report" is "safe". Increment counter if "safe"
                is_safe = True
                level_list = [int(i) for i in report.strip().split(' ')]
                if len(level_list) > 1:
                    # Test must be performed if there are at least two levels. For less than two levels, it is considered safe
                    expected_sign = 1 if (level_list[1] - level_list[0]) > 0 else -1
                    for i in range(len(level_list) - 1):
                        level = level_list[i]
                        next_level = level_list[i + 1]
                        difference = next_level - level
                        sign = 1 if difference > 0 else -1
                        if abs(difference) > 3 or difference == 0 or sign != expected_sign:
                            is_safe = False
                            break
                n_safe += is_safe
            except Exception as e:
                pass
    print(n_safe)




if __name__ == '__main__':
    main()
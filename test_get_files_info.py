from functions.get_files_info import get_files_info


def main():
    test_cases = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../"),
    ]
    # list comprehension and unpacking to get the arguments right.
    test_res = [get_files_info(*test) for test in test_cases]

    for res in test_res:
        print(res)


if __name__ == "__main__":
    main()

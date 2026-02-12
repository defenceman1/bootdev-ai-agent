from functions.get_file_content import get_file_content


def main():
    test_cases_content = [
        ("calculator", "main.py"),
        ("calculator", "pkg/calculator.py"),
        ("calculator", "/bin/cat"),
        ("calculator", "pkg/does_not_exist.py"),
    ]

    test_res_content = [get_file_content(*test) for test in test_cases_content]

    for res in test_res_content:
        print(res)


if __name__ == "__main__":
    main()

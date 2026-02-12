from functions.get_files_info import get_files_info


def main():
    test_cases_info = [
        ("calculator", "."),
        ("calculator", "pkg"),
        ("calculator", "/bin"),
        ("calculator", "../"),
    ]

    test_res_info = [get_files_info(*test) for test in test_cases_info]

    for res in test_res_info:
        print(res)


if __name__ == "__main__":
    main()

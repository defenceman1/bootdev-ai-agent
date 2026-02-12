from functions.run_python_file import run_python_file


def main():
    test_run_file = [
        ("calculator", "main.py"),
        ("calculator", "main.py", ["3 + 5"]),
        ("calculator", "tests.py"),
        ("calculator", "../main.py"),
        ("calculator", "nonexistent.py"),
        ("calculator", "lorem.txt"),
    ]

    test_res_run = [run_python_file(*test) for test in test_run_file]

    for res in test_res_run:
        print(res)


if __name__ == "__main__":
    main()

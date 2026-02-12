from functions.write_file import write_file


def main():
    test_write_file = [
        ("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
        ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("calculator", "/tmp/temp.txt", "this should not be allowed"),
    ]

    test_res_write = [write_file(*test) for test in test_write_file]

    for res in test_res_write:
        print(res)


if __name__ == "__main__":
    main()

from functions import get_file_content

list_of_tests = [("calculator", "main.py"),
                 ("calculator", "pkg/calculator.py"),
                 ("calculator", "/bin/cat"),
                 ("calculator", "pkg/does_not_exist.py")]

for test in list_of_tests:
    print(f"{get_file_content.get_file_content(test[0], test[1])}\n")

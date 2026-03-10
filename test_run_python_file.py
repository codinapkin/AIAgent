from functions import run_python_file

list_of_tests = [("calculator", "main.py"),
                 ("calculator", "main.py", ["3 + 5"]),
                 ("calculator", "tests.py"),
                 ("calculator", "../main.py"),
                 ("calculator", "nonexistent.py"),
                 ("calculator", "lorem.txt")]

for test in list_of_tests:
    if len(test) == 3:
        print(f"{run_python_file.run_python_file(test[0], test[1], test[2])}\n")
    else:
        print(f"{run_python_file.run_python_file(test[0], test[1])}\n")
from functions import write_file

list_of_tests = [("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
                 ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
                 ("calculator", "/tmp/temp.txt", "this should not be allowed"),]

for test in list_of_tests:
    print(f"{write_file.write_file(test[0], test[1], test[2])}\n")
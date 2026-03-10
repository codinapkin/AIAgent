from functions import get_files_info


list_of_tests = [("calculator", "."),
                 ("calculator", "pkg"),
                 ("calculator", "/bin"),
                 ("calculator", "../")]
    
for test in list_of_tests:
    print("Result for current directory:")
    print(f"{get_files_info.get_files_info(test[0], test[1])}\n")




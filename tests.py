#from functions.get_files_info import get_files_info
#from functions.get_file_content import get_file_content
#from functions.write_file import write_file
from functions.run_python_file import run_python_file

def main():
    working_directory = "calculator"
    
    # Test get_files_info
    #print(get_files_info(working_directory))
    #print(get_files_info(working_directory, "pkg"))
    #print(get_files_info(working_directory, "/bin"))
    #print(get_files_info(working_directory, "../"))

    # Test get_files_content
    #print(get_file_content(working_directory, "lorem.txt"))
    #print(get_file_content(working_directory, "main.py"))
    #print(get_file_content(working_directory, "pkg/calculator.py"))
    #print(get_file_content(working_directory, "/bin/cat"))
    #print(get_file_content(working_directory, "pkg/does_not_exist.py"))

    # Test wrire_file
    #print(write_file(working_directory, "lorem.txt", "wait, this isn't lorem ipsum"))
    #print(write_file(working_directory, "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    #print(write_file(working_directory, "/tmp/temp.txt", "this should not be allowed"))

    # Test run_python_file
    print(run_python_file(working_directory, "main.py"))
    print(run_python_file(working_directory, "main.py", ["3 + 5"]))
    print(run_python_file(working_directory, "tests.py"))
    print(run_python_file(working_directory, "../main.py"))
    print(run_python_file(working_directory, "nonexistent.py"))

if __name__ == "__main__":
    main()
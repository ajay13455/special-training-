filename = input("Enter file name: ")
try:
    with open(filename,"r") as f:
        content = f.readlines()

        if len(content) == 0:
            print("file is empty")

        else:
            print(f"Total number of lines: {len(content)}")
except FileNotFoundError:
    print("file doesnot exist")

finally:
    print("operation completed")                    
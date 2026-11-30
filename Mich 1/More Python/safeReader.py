# readerLib.py
from pathlib import Path

def readBool(prompt:str) -> bool:
    ok = False
    while not ok:
        try:
            data = bool(input(prompt))
        except:
            print("Error! Input should be True / False")
        else:
            return data


def readInt(prompt:str) -> int:
    try:
        data = int(input(prompt))
    except:
        print("Error!!!! input should be a string")
    else:
        return data

def readFloat(prompt:str) -> int:
    try:
        data = float(input(prompt))
    except:
        print("Error!!!! input should be a float")
    else:
        return data
def readIdentifier(prompt:str) -> str:
    """
        A valid string starting with an upper or lowercase
        letter, no spaces but also may contain _ alphabetical
        characters and digits

    """
    pass


def readExistingFileName(prompt:str) -> str:
    """
        Prompt for a file in the current directory.
        Accept only once the file exists.

    """
    fileName = str() # file name we will prompt for
    script_dir = Path(__file__).resolve().parent
    data_file = script_dir / fileName
    
    #check data_file exists....
    print(data_file)


def main():
    print(readBool("Enter True or False:"))
    print(readInt("Enter an integer:"))
    print(readFloat("Enter a float:"))
    varName = readIdentifier("Enter a valid variable identifier:")
    print(f"varName = {varName}")
    fileName = readExistingFileName("Enter a file in this directory:")
    print(f"fileName = {fileName}")
    
if __name__ == "__main__":
    main()
    
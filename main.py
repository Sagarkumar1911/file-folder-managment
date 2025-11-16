import os 
from pathlib import Path
import shutil
print("option :-")
print("1. Creaate folder")
print("2.Reade file and folder")
print("3. uodate folder")
print("4. delete folder")
print("5.Create a file")
print("6. Read a file")
print("7. Update a file")
print("8. Delete a file")
choice = int(input("Enter your choice: "))
def create_folder():
    try:
        
        name = input("Enter folder name: ")
        p = Path(name)
        p.mkdir(exist_ok=True)
        print("folder created successfully")
    except Exception as err:
        print("soorry an error occured: ", err)    
def read_folder():
    try:
        p=Path("")
        items = list(p.rglob("*"))
        for i,item in enumerate (items):
            print(f"{i+1}. {item}")
    except Exception as err:
        print("sorry an error occured: ", err) 
        
def update_folder():
    try:
        
        read_folder()
        old_name = input("Enter the folder name to be updated: ")
        p=Path(old_name)
        if p.exists() and p.is_dir():
            new_name = input("Enter the new folder name: ")
            new_p = Path(new_name)
            p.rename(new_name)
            print("Folder updated successfully")
        else:
            print("Folder does not exist") 
    except Exception as err:
        print("sorry an error occured: ", err)  
        
      
def delete_folder():
    try:
        read_folder()
        name = input("Enter the folder name to be deleted: ")
        p = Path(name)
        if p.exists() and p.is_dir():
            shutil.rmtree(p)
            print("Folder deleted successfully")
        else:
            print("Folder does not exist")
    except Exception as err:
        print("sorry an error occured: ", err)              
        
def create_file():
    try:
        read_folder()
        name = input("Enter file name: ")
        p = Path(name)
        if not p.exists():
            with open(name, 'w') as f:
                content = input("Enter file content: ")
                f.write(content)
            print("File created successfully")
        else:
            print("File already exists")    
    except Exception as err:
        print("sorry an error occured: ", err)        
 
def read_file():
    read_folder()
    name =input("Enter file name to read: ")
    p = Path(name)
    try:
        if p.exists() and p.is_file():
            with open(name, 'r') as f:
                content = f.read()
                print("File content:")
                print(content)
        else:
            print("File does not exist")
    except Exception as err:
        print("sorry an error occured: ", err)
def update_file():
    read_folder()
    name = input("Enter file name to update: ")
    p = Path(name)
    try:
        if p.exists() and p.is_file():
            print("option")
            print("1..rename file")
            print("2..append content to file")
            print("3..overwrite file content")
            choice = int(input("Enter your choice: "))
            if choice == 1:
                new_name = input("Enter new file name: ")
                new_p = Path(new_name)
                if not new_p.exists():
                    
                    p.rename(new_name)
                    print("File renamed successfully")
                else:
                    print("File with the new name already exists")    
            if choice == 2:
                with open(name, 'a') as f:
                    content = input("Enter content to append: ")
                    f.write(content)
                print("Content appended successfully")
            if choice == 3:
                with open(name, 'w') as f:
                    content = input("Enter new content to overwrite: ")
                    f.write(content)
                print("File content overwritten successfully")
    
        else:
            print("File does not exist")
    except Exception as err:
        print("sorry an error occured: ", err)   

def delete_file():
    read_folder()
    name = input("Enter file name to delete: ")
    p = Path(name)
    try:
        if p.exists() and p.is_file():
            p.unlink()
            print("File deleted successfully")
        else:
            print("File does not exist")    
    except Exception as err:
        print("sorry an error occured: ", err)                         
                         
if choice == 1:
    create_folder()
if choice == 2:
    read_folder()
    
if choice == 3:
    update_folder() 
if choice == 4:
    delete_folder()  
if choice == 5:
    create_file()
if choice == 6:
    read_file()
if choice == 7:
    update_file() 
    
if choice == 8:
    delete_file()
                        
    
"""
Section C: File operations chosen by a command line argument.

Usage:
    python C_file_operations.py read     -> display a file's contents
    python C_file_operations.py append   -> append source file to destination file
    python C_file_operations.py find     -> count how often a word occurs in a file
    any other option                     -> prints "Invalid Input"
"""

import string
import sys


def read_file():
    """Ask for a file name and display its data on the console."""
    file_name = input("Enter file name: ")
    with open(file_name, "r") as f:
        print(f.read())


def append_file():
    """Ask for a source and destination file; append source data to destination."""
    source = input("Enter source file name: ")
    destination = input("Enter destination file name: ")
    with open(source, "r") as src:
        data = src.read()
    with open(destination, "a") as dest:   # "a" mode adds to the end of the file
        dest.write(data)
    print("Data of", source, "appended to", destination)


def find_word():
    """Ask for a file name and a word; display how many times the word occurs."""
    file_name = input("Enter file name: ")
    word = input("Enter word to search: ")
    with open(file_name, "r") as f:
        words = f.read().split()
    # Compare whole words, ignoring case and surrounding punctuation
    count = 0
    for w in words:
        if w.strip(string.punctuation).lower() == word.lower():
            count += 1
    print("The word '" + word + "' occurs", count, "times in", file_name)


# sys.argv[0] is the script name, sys.argv[1] is the option given by the user
option = sys.argv[1] if len(sys.argv) > 1 else ""

if option == "read":
    read_file()
elif option == "append":
    append_file()
elif option == "find":
    find_word()
else:
    print("Invalid Input")

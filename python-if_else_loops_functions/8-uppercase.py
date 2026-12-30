#!/usr/bin/python3
def uppercase(str):
    for char in str:
        code = ord(char)
        if ord("a") <= code <= ord("z"):
            code -= 32
        print("{}".format(chr(code)), end="")
    print("{}".format(""))

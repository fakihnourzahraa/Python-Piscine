import sys


def main(args, len):
    """This function takes the arguments and counts each variable
    (characters integers etc) and prints them"""
    if len == 1:
        print("What is the text to count?")
        args = sys.stdin.readline()
    else:
        args = args[1]
    chars = 0
    upper = 0
    lower = 0
    punc = 0
    spaces = 0
    digits = 0
    for c in args:
        if str.isspace(c) or ' ' <= c <= '~':
            chars += 1
        if str.isupper(c):
            upper += 1
        if str.islower(c):
            lower += 1
        if str.isdigit(c):
            digits += 1
        if str.isspace(c):
            spaces += 1
        if '!' <= c <= '/' or ':' <= c <= '@' or '[' <= c <= '' or '{' <= c <= '~':
            punc +=1
    print(f"The text contains {chars} characters:")
    print(upper, "upper letters")
    print(lower, "lower letters")
    print(punc, "punctuation letters")
    print(spaces, "spaces")
    print(digits, "digits")


if __name__ == "__main__":
    main(sys.argv, len(sys.argv))

def main():
    names = ["Mario", "Prince", "Luigi","bowser"]
    for i in names:
        print(write_letter(i, "Mario"))
    # for i in range(len(names)):
    # print(write_letter(names[i], "Mario"))
    # print(write_letter("Mario", "Prince"))


def write_letter(reciever,sender):
    return f"""
__________________
Dear {reciever},
\nThank you for your letter.
 I am sorry that our {sender} are so far apart. 
 I hope we can meet in person one day.\n\nSincerely,\n
 {sender}
__________________
"""


main()
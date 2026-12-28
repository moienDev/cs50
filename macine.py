emoticon = "v.v"

def main():
    global emoticon
    say("Is there ")
    emoticon = ":d"
    say("I think ")

def say(phrase):
    print(phrase+" "+emoticon)


main()
print(emoticon)
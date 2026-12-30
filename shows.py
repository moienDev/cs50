SHOWS = [
    " avatar: the last air bender",
    "  ben 10",
    "arthur",

]


def main():
    cleaned_show =  []
    for i in SHOWS:
        cleaned_show.append(i.strip().title())

    print(','.join(cleaned_show))
    # print(cleaned_show)


main()

def main():
    
    words = get_words("address.txt") 
    lower_case = [word.lower() for word in words if len(word) > 9]

    counts = {word:lower_case.count(word) for word in lower_case}

    save_counts(counts)

    # for i in lower_case:
    #     if i in counts:
    #         counts[i] +=1
    #     else:
    #         counts[i] = 1


def get_words(address):
    with open(address, "r", encoding="utf-8") as file:
              return [word for line in file for word in line.split()]

def save_counts(counts):
    with open("counts.txt", "w", encoding="utf-8") as file:
        for word, count in counts.items():
            file.write(f"{word} {count}\n")


main()
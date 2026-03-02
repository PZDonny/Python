def getWords(fileName):
    words = []
    with open(fileName, 'r') as f:
        for line in f:
            for word in line.split():
                words.append(word.upper())
    return words

def getUniqueWords(words):
    dict = {}
    for word in words:
        number = dict.get(word, None)
        if number == None:
            dict[word] = 1
        else:
            dict[word] = number + 1
    return dict

def printMostFrequentWord(uniqueWords):
    max_count = max(uniqueWords.values())
    for (word, count) in uniqueWords.items():
        if count == max_count:
            print(f'Most frequent word: {word}')
            break

def main():
    fileName = input("Enter the filename: ")
    words = getWords(fileName)
    uniqueWords = getUniqueWords(words)
    printMostFrequentWord(uniqueWords)
    

if __name__ == "__main__":
    main()
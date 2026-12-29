def capitalize_words(sentence):
    """Capitalize the first letter of each word in the sentence"""
    words = sentence.split()
    for i in range(len(words)):
        words[i] = words[i].capitalize()
    return " ".join(words)

def main():
    sentence = "hello world, this is a test."
    capitalized_sentence = capitalize_words(sentence)
    print(capitalized_sentence)
    # Expected output: "Hello World, This Is A Test."

if __name__ == "__main__":
    main()

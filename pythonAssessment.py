with open("News Article for Python Assessment.txt", "r", encoding="utf-8-sig") as file:
    article = file.read()

def count_specific_word(text, word):
    count = text.lower().count(word.lower())
    return count
print(count_specific_word(article, "Apple"))

def identify_most_common_word(text):
    if not text:
        return None
    words = text.split()
    word_counts = {}
    for word in words:
        word = word.lower()
        word_counts[word] = word_counts.get(word, 0) + 1
    if not word_counts:
        return None
    return max(word_counts, key=word_counts.get)

print(identify_most_common_word(article))

def calculate_average_word_length(text):
    if not text:
        return 0
    text = text.translate(str.maketrans("", "", "\"'.,!?;:()[]{}<>"))

    words = text.split()
    if not words:
        return 0

    total_length = sum(len(word) for word in words)

    average = total_length / len(words)

    return (average)

result = calculate_average_word_length(article)

print(result)

def count_paragraphs(text):
    if not text:
        return 1

    paragraphs = text.strip().split("\n\n")

    return len(paragraphs)


number_of_paragraphs = count_paragraphs(article)
print(number_of_paragraphs)

def count_sentences(text):
    if not text:
        return 1

    count = 0
    index = 0

    while index < len(text):
        if text[index] in ".!?":
            count += 1

        index += 1

    return count


number_of_sentences = count_sentences(article)
print(number_of_sentences)


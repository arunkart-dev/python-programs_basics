sentence = "hello world"
for i in sentence:
    if sentence.count(i) > 1:
        print(i)
        print(sentence.count(i))
        break
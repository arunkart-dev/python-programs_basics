sentence = "Hello world"
freq = {}
for ch in sentence:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1
print("Frequency : ",freq)



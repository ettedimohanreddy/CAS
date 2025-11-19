sentence="Iam the one who lost the battale of the war in game of thrones"
def word_freq(sentence):
    sentence=sentence.lower()
    words=sentence.split()
    freq={}
    for word in words:
        if word not in freq:
            freq[word]=1
        else:
            freq[word]+=1
    return freq
result=word_freq(sentence)
print(result)


paragraph = ("To be, or not to be, that is the question: "
              "Whether tis nobler in the mind to suffer "
              "The slings and arrows of outrageous fortune, "
              "Or to take arms against a sea of troubles, "
              "And by opposing end them.")
words=paragraph.lower().split()
print(words)
count=len(set(words))
print(count)
freq={}
for word in words:
    if word in freq:
        freq[word]+=1
    else:
        freq[word]=1
print(freq)
sortfreq=sorted(freq.items(),key=lambda x:x[1],reverse=True)[:5]
print(sortfreq)
once={word for word,count in freq.items() if count==1}
print(once)
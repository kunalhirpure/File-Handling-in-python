with open('myfile.txt','r') as f:
    text = f.read()

words_to_remove = ["akash"]

words = text.split()

filtered_words = []
for word in words:
    if word not in words_to_remove:
        filtered_words.append(word)

updated_text = ' '.join(filtered_words)

with open('myfile.txt','w')as f:
    f.write(updated_text)

print("words removed successsfully!")
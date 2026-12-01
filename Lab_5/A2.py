
import re
text = input("Введите текст: ")
sentences = re.split(r'(?<=[.!?])\s+', text.strip())
sentences = [sentence.strip() for sentence in sentences if sentence.strip()]
for sentence in sentences:
    print(sentence)
print("Предложений в тексте:", len(sentences))

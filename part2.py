# text-based analysis
from textblob import TextBlob
with open("text.txt","r") as file:
    text=file.read()
print(text)
blob=TextBlob(text)
sentiment=blob.sentiment.polarity #-1 to 1
print(sentiment)
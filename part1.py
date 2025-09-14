#webpage-based analysis
from newspaper import Article
from textblob import TextBlob
url = "https://www.ndtv.com/world-news/charlie-kirk-was-warned-he-would-be-100-killed-before-utah-shooting-9272558"
article = Article(url)
article.download()   #get into script
article.parse()        # make it readable
article.nlp()       #prepare for NLP process

text=article.summary        #full text in website
print(text)

blob=TextBlob(text)
sentiment= blob.sentiment.polarity # -1 to 1
if sentiment < 0:
    print("\nNegative Review")
elif sentiment==0:
    print("\nNeutral Review")
else:
    print("\nPositive Review")
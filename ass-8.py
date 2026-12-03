#Q.1

import re
import nltk

from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.probability import FreqDist

# Step 1: Download required NLTK resources
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

# Step 2: Write a paragraph
text = """
Artificial Intelligence is transforming the modern world.
It helps people solve complex problems quickly and efficiently.
AI is used in healthcare, education, transportation, and business.
Machine learning allows computers to learn from data and improve their performance.
Although AI offers many benefits, it should be used responsibly.
I believe Artificial Intelligence will play an important role in shaping our future.
"""

print("Original Text:\n", text)

# Step 3: Convert to lowercase and remove punctuation
clean_text = re.sub(r'[^\w\s]', '', text.lower())

print("\nCleaned Text:\n", clean_text)

# Step 4: Word and sentence tokenization
words = word_tokenize(clean_text)
sentences = sent_tokenize(text)

print("\nWord Tokens:\n", words)
print("\nSentence Tokens:\n", sentences)

# Step 5: Compare split() and word_tokenize()
print("\nUsing split():\n", text.split())
print("\nUsing word_tokenize():\n", word_tokenize(text))

# Step 6: Remove stopwords
stop_words = set(stopwords.words('english'))

filtered_words = [
    word for word in words
    if word not in stop_words
]

print("\nWords after removing stopwords:\n", filtered_words)

# Step 7: Word frequency distribution
fdist = FreqDist(filtered_words)

print("\nWord Frequency Distribution:")
print(fdist)

print("\nMost Common Words:")
print(fdist.most_common())



#Q.2

import re
import nltk

from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer

# Step 1: Download required resources
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Step 2: Write the same paragraph from Q1
text = """
Artificial Intelligence is transforming the modern world.
It helps people solve complex problems quickly and efficiently.
AI is used in healthcare, education, transportation, and business.
Machine learning allows computers to learn from data and improve their performance.
Although AI offers many benefits, it should be used responsibly.
I believe Artificial Intelligence will play an important role in shaping our future.
"""

# Step 3: Extract alphabet-only words
alphabet_words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

print("Alphabet-only words:\n", alphabet_words)

# Step 4: Remove stopwords
stop_words = set(stopwords.words('english'))

filtered_words = [
    word for word in alphabet_words
    if word not in stop_words
]

print("\nAfter Stopword Removal:\n", filtered_words)

# Step 5: Perform stemming
ps = PorterStemmer()

stemmed_words = [
    ps.stem(word)
    for word in filtered_words
]

print("\nStemmed Words:\n", stemmed_words)

# Step 6: Perform lemmatization
lemmatizer = WordNetLemmatizer()

lemmatized_words = [
    lemmatizer.lemmatize(word)
    for word in filtered_words
]

print("\nLemmatized Words:\n", lemmatized_words)

# Step 7: Compare results
print("\nComparison:")

for original, stemmed, lemma in zip(
    filtered_words,
    stemmed_words,
    lemmatized_words
):
    print(original, "->", stemmed, "->", lemma)


#Q.3 

from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer

# Step 1: Create three short texts
texts = [
    "Artificial intelligence helps machines learn and solve problems.",
    "Machine learning uses data to make intelligent predictions.",
    "Blockchain technology provides secure and transparent transactions."
]

# Step 2: Bag of Words using CountVectorizer
cv = CountVectorizer()

bow_matrix = cv.fit_transform(texts)

print("Vocabulary:")
print(cv.get_feature_names_out())

print("\nBag of Words Matrix:")
print(bow_matrix.toarray())

# Step 3: Calculate TF-IDF scores
tfidf = TfidfVectorizer()

tfidf_matrix = tfidf.fit_transform(texts)

print("\nTF-IDF Matrix:")
print(tfidf_matrix.toarray())

# Step 4: Extract top 3 keywords from each text
feature_names = tfidf.get_feature_names_out()

for i, text in enumerate(texts):

    scores = tfidf_matrix[i].toarray()[0]

    top_indices = scores.argsort()[-3:][::-1]

    print(f"\nText {i+1}: {text}")
    print("Top 3 Keywords:")

    for index in top_indices:
        print(feature_names[index], ":", round(scores[index], 3))


#Q.4 

import re
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# 1. Two technology-related texts

text1 = """
Artificial intelligence enables machines to perform tasks that require human intelligence.
AI systems learn from data and recognize patterns.
Machine learning helps computers make predictions.
AI is widely used in healthcare, education, and transportation.
"""

text2 = """
Blockchain is a technology used to store data securely.
It maintains a distributed and transparent digital ledger.
Blockchain supports cryptocurrencies and secure transactions.
It removes the need for a central authority.
"""


# 2. Preprocessing and tokenization

stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    tokens = word_tokenize(text)
    tokens = [word for word in tokens if word not in stop_words]
    return tokens

tokens1 = preprocess(text1)
tokens2 = preprocess(text2)

print("Tokens in Text 1:", tokens1)
print("Tokens in Text 2:", tokens2)


# 3. Jaccard Similarity

set1 = set(tokens1)
set2 = set(tokens2)

intersection = set1.intersection(set2)
union = set1.union(set2)

jaccard_similarity = len(intersection) / len(union)

print("\nCommon words:", intersection)
print("Jaccard Similarity:", round(jaccard_similarity, 3))


# 4. Cosine Similarity using TF-IDF

tfidf = TfidfVectorizer()

tfidf_matrix = tfidf.fit_transform([
    " ".join(tokens1),
    " ".join(tokens2)
])

cosine_score = cosine_similarity(
    tfidf_matrix[0:1],
    tfidf_matrix[1:2]
)

print("\nCosine Similarity:", round(cosine_score[0][0], 3))


# 5. Comparison and analysis

print("\n--- Similarity Comparison ---")

print("Jaccard Similarity:", round(jaccard_similarity, 3))
print("Cosine Similarity:", round(cosine_score[0][0], 3))

print("\nAnalysis:")
print("Jaccard measures the overlap between unique words.")
print("Cosine compares TF-IDF weighted text vectors.")
print("Cosine provides a more nuanced comparison by considering word importance.")


#Q.5. 

from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt


# 1. Product reviews

reviews = [
    "The smartphone has an excellent camera and amazing battery life. I absolutely love it.",
    "Amazing performance, beautiful design, and very smooth experience. Highly recommended.",
    "The phone is terrible. The battery drains quickly and the camera quality is very poor.",
    "I am disappointed with this product. It is slow and not worth the price.",
    "The phone is available in three different colours. It has a standard display."
]


# 2. Sentiment analysis and classification

positive_reviews = []

for review in reviews:

    blob = TextBlob(review)

    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0:
        sentiment = "Positive"
        positive_reviews.append(review)

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    print("\nReview:", review)
    print("Polarity:", round(polarity, 3))
    print("Subjectivity:", round(subjectivity, 3))
    print("Sentiment:", sentiment)


# 3. Generate Word Cloud using positive reviews

positive_text = " ".join(positive_reviews)

if positive_text.strip():

    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white'
    ).generate(positive_text)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title("Word Cloud of Positive Reviews")
    plt.show()

else:
    print("\nNo positive reviews available to generate a word cloud.")




#Q.6.

from textblob import TextBlob
from wordcloud import WordCloud
import matplotlib.pyplot as plt


# 1. Product reviews

reviews = [
    "The smartphone has an excellent camera and amazing battery life. I absolutely love it.",
    "Amazing performance, beautiful design, and very smooth experience. Highly recommended.",
    "The phone is terrible. The battery drains quickly and the camera quality is very poor.",
    "I am disappointed with this product. It is slow and not worth the price.",
    "The phone is available in three different colours. It has a standard display."
]


# 2. Sentiment analysis and classification

positive_reviews = []

for review in reviews:

    blob = TextBlob(review)

    polarity = blob.sentiment.polarity
    subjectivity = blob.sentiment.subjectivity

    if polarity > 0:
        sentiment = "Positive"
        positive_reviews.append(review)

    elif polarity < 0:
        sentiment = "Negative"

    else:
        sentiment = "Neutral"

    print("\nReview:", review)
    print("Polarity:", round(polarity, 3))
    print("Subjectivity:", round(subjectivity, 3))
    print("Sentiment:", sentiment)


# 3. Generate Word Cloud using positive reviews

positive_text = " ".join(positive_reviews)

if positive_text.strip():

    wordcloud = WordCloud(
        width=800,
        height=400,
        background_color='white'
    ).generate(positive_text)

    plt.figure(figsize=(10, 5))
    plt.imshow(wordcloud, interpolation='bilinear')
    plt.axis('off')
    plt.title("Word Cloud of Positive Reviews")
    plt.show()

else:
    print("\nNo positive reviews available to generate a word cloud.")




import numpy as np
import textwrap

from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense


# 1. Training paragraph

text = """
Technology is changing the way people learn and communicate.
Students use computers and the internet to access information.
Online education makes learning more flexible and convenient.
Artificial intelligence helps students understand difficult concepts.
Teachers use digital tools to make lessons interactive.
Technology also allows people to collaborate from different locations.
However, students should use technology wisely.
Too much screen time can affect concentration and health.
Learning requires curiosity, practice, and patience.
Technology can support education, but it cannot replace human creativity.
A good learning environment combines technology with effective teaching.
"""


# 2. Tokenization

tokenizer = Tokenizer()
tokenizer.fit_on_texts([text])

total_words = len(tokenizer.word_index) + 1

print("Word Index:", tokenizer.word_index)
print("Total Words:", total_words)


# 3. Create input sequences

sentences = text.split('.')

input_sequences = []

for sentence in sentences:

    token_list = tokenizer.texts_to_sequences([sentence])[0]

    for i in range(1, len(token_list)):
        n_gram_sequence = token_list[:i+1]
        input_sequences.append(n_gram_sequence)


# 4. Prepare training data

max_sequence_len = max(len(seq) for seq in input_sequences)

input_sequences = pad_sequences(
    input_sequences,
    maxlen=max_sequence_len,
    padding='pre'
)

X = input_sequences[:, :-1]
y = input_sequences[:, -1]


# 5. Build LSTM model

model = Sequential()

model.add(Embedding(
    input_dim=total_words,
    output_dim=32
))

model.add(LSTM(64))

model.add(Dense(total_words, activation='softmax'))

model.compile(
    loss='sparse_categorical_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

model.summary()


# 6. Train model

model.fit(
    X,
    y,
    epochs=150,
    verbose=1
)


# 7. Generate new text

def generate_text(seed_text, next_words):

    for _ in range(next_words):

        token_list = tokenizer.texts_to_sequences([seed_text])[0]

        token_list = pad_sequences(
            [token_list],
            maxlen=max_sequence_len - 1,
            padding='pre'
        )

        predicted = model.predict(token_list, verbose=0)

        predicted_index = np.argmax(predicted, axis=-1)[0]

        output_word = tokenizer.index_word.get(predicted_index, '')

        if output_word:
            seed_text += " " + output_word

    return seed_text


seed_text = "technology"

generated_text = generate_text(seed_text, 25)

print("\nGenerated Text:")
print(textwrap.fill(generated_text, width=70))

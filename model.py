import json
from stop_words import get_stop_words
from nltk.tokenize import WordPunctTokenizer
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import CountVectorizer
from gensim.corpora import Dictionary
from gensim.models import LdaModel
import numpy as np

# import nltk
# import ssl

# try:
#     _create_unverified_https_context = ssl._create_unverified_context
# except AttributeError:
#     pass
# else:
#     ssl._create_default_https_context = _create_unverified_https_context

# nltk.download()

with open('data.json') as f:
    data = json.load(f)

text = []
for person in data:
    text.append(person["Last Statement"])

tokenizer = WordPunctTokenizer()
def tokenize_and_lemmatize(text):
    text_tokens = tokenizer.tokenize(text)

    # lematize the corpus
    lem = WordNetLemmatizer()
    for i in range(len(text_tokens)):
            text_tokens[i] = lem.lemmatize(text_tokens[i])
    return text_tokens

en_stops = get_stop_words('en')
stop_words = set()
for stop_word in en_stops:
    stop_words.update(tokenize_and_lemmatize(stop_word))
stop_words.update(['none', '!', '?', ';', ':', '"', '\'', '...', '."', '.,', '-', '--', '(', ')', '[', ']', '’', '–'])

cv = CountVectorizer(min_df=3, max_df=0.5, lowercase=True, 
                     ngram_range=(1,1), stop_words=stop_words, tokenizer=tokenize_and_lemmatize)
text_dtm = cv.fit_transform(text)
print(text_dtm.shape)

text_dtm_tokens = cv.inverse_transform(text_dtm)

lda_dict = Dictionary(text_dtm_tokens)
text_corpus = list(map(lambda x: lda_dict.doc2bow(x), text_dtm_tokens))
num_topics = 5
iterations = 1000
lda_model = LdaModel(passes=50, corpus=text_corpus, num_topics=num_topics, iterations=iterations, random_state=123)

def compute_lda_topic_probs(text_doc, model):
    doc_topics = model.get_document_topics(text_doc, minimum_probability=0.)
    # convert to probability array
    doc_topic_ids, doc_topic_probs = zip(*doc_topics)
    return doc_topic_probs

text_lda_topic_probs = np.array(list(map(lambda x: compute_lda_topic_probs(x, lda_model), text_corpus)))
text_lda_topic_expected_prob = text_lda_topic_probs.mean(axis=0)
print(f'expected value of LDA topics =\n{text_lda_topic_expected_prob}')

def show_top_words_all_topics(model, model_dict, num_topics, words_per_topic):
    topic_ids = list(range(num_topics))
    top_words_all_topics = []
    for topic_i in topic_ids:
        topic_word_id_scores_i = model.get_topic_terms(topic_i, topn=words_per_topic)
        topic_word_ids_i, topic_word_scores_i = zip(*topic_word_id_scores_i)
        # convert word ID to words
        topic_words_i = list(map(model_dict.get, topic_word_ids_i))
        top_words_all_topics.append(topic_words_i)
        print(f'topic {topic_i} has top words: \n\t{", ".join(topic_words_i)}')
    return top_words_all_topics

words_per_topic = 100
with open('top_words.json', 'w') as f:
    json.dump(show_top_words_all_topics(lda_model, lda_dict, num_topics, words_per_topic), f, indent=4)

# assign a topic to each set of words
def show_top_topics_per_article(doc_topic_probs):
    top_topics = []
    for article_topic_probs in doc_topic_probs:
        top_topic = None
        top_prob = None
        for i, topic_prob in enumerate(article_topic_probs):
            if top_prob is None or topic_prob >= top_prob:
                top_topic = i
                top_prob = topic_prob
        top_topics.append(top_topic)
    return top_topics

with open('top_topics.json', 'w') as f:
    json.dump(show_top_topics_per_article(text_lda_topic_probs), f, indent=4)

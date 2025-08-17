import json
from nltk.tokenize import WordPunctTokenizer
from scipy import spatial

with open('data.json') as f:
    data = json.load(f)

with open('vad_data.json') as f:
    vad_data = json.load(f)

text = []
for person in data:
    text.append(person["Last Statement"])

tokenizer = WordPunctTokenizer()

def determineEmotion(v, a, d):
    emotions = {
        'disgust': [-0.43, 0.67, 0.34], 
        'anger': [0.76, 0.48, 0.35],  
        'fear': [0.40, 0.67, -0.13],
        'joy': [-0.60, 0.35, 0.11],
        'sadness': [-0.64, 0.60, -0.43],
        'surprise': [-0.63, 0.27, -0.33],
    }
    res = {}
    for emotion, emotion_score in emotions.items():
        res[emotion] = 1 - spatial.distance.cosine([v, a, d], emotion_score)
    # min = None
    # min_score = 0
    # for emotion, score in res.items():
    #     if score > min_score:
    #         min = emotion
    #         min_score = score
    # return min
    return res

# calculate vad_data scores for the test data
# text = ["death"]
for statement in text:
    res = {
        'disgust': 0,
        'anger': 0,
        'fear': 0,
        'joy': 0,
        'sadness': 0,
        'surprise': 0,
        }
    count = 0
    vscore = 0
    ascore = 0
    dscore = 0
    text_tokens = tokenizer.tokenize(statement)
    for word in text_tokens:
        if word not in vad_data:
            continue
        vscore += vad_data[word]['v']
        ascore += vad_data[word]['a']
        dscore += vad_data[word]['d']
        count += 1
    if count == 0:
        continue
    sum = vscore+ascore+dscore
    vscore /= sum
    ascore /= sum
    dscore /= sum
    # print(vscore, ascore, dscore)
    # vscore /= len(text_tokens)
    # ascore /= len(text_tokens)
    # dscore /= len(text_tokens)
    # print(vscore, ascore, dscore)
    # emotion = determineEmotion(vscore, ascore, dscore)
    # if emotion not in res:
    #     res[emotion] = 0
    # res[emotion] += 1
    similarity = determineEmotion(vscore, ascore, dscore)
    for emotion in res:
        res[emotion] += similarity[emotion]
sorted_res = dict(sorted(res.items(), key=lambda x:x[1], reverse=True))
print(sorted_res)

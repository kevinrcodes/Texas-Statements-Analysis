import json
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np

with open('data.json') as f:
    data = json.load(f)

with open('top_topics.json') as f:
    top_topics_per_article = json.load(f)

def normalize(collection):
    if type(collection[0]) is list:
        newList = [normalize(x) for x in collection]
    else:
        total = sum(collection)
        newList = [x / total for x in collection]
    return newList

num_topics = 5
distribution = [0 for _ in range(num_topics)]
for topic in top_topics_per_article:
    distribution[topic] += 1
distribution = normalize(distribution)
# print(distribution)

# interval_len = 5
# topic_prob_per_interval = [[0 for _ in range(num_topics)] for _ in range(8)]
# for i, person in enumerate(data):
#     date = person["Date"]
#     if date[-2:] >= "82":
#         date = date[:-2]+"19"+date[-2:]
#     else:
#         date = date[:-2]+"20"+date[-2:]
#     date = datetime.strptime(date, "%m/%d/%Y")
#     topic_prob_per_interval[(date.year-1982)//interval_len][top_topics_per_article[i]] += 1
# # topic_prob_per_interval = normalize(topic_prob_per_interval)
# print(topic_prob_per_interval)
interval = 5
years_per_topic = [[] for _ in range(5)]
for i, person in enumerate(data):
    date = person['Date']
    year = int(('19' if date[-2:] >= '82' else '20')+date[-2:])
    years_per_topic[top_topics_per_article[i]].append(year)

fig, axes = plt.subplots(figsize=(8, 4), nrows=5)

colors = ['blue', 'springgreen', 'yellow', 'teal', 'orange']
for i in range(5):
    axes[i].hist(years_per_topic[i])
    # axes[i].set_title(f"Topic {i}")
    axes[i].set_xticks(range(1982, 2018, 5))

fig.suptitle('Topic Distribution Per 5 Years')
plt.xlabel('5 Year Intervals')
axes[2].set_ylabel('Frequency')
plt.tight_layout()
plt.show()

from collections import Counter
import nltk
import numpy as np
import json
from nltk.tokenize import WordPunctTokenizer


def ngram_transitions(summaries, n):
    transitions = {}
    # pos_to_token = {}
    for summary in summaries:
        # tokenize text
        tokenizer = WordPunctTokenizer()
        tokens = tokenizer.tokenize(summary)
        # add special tokens
        tokens = ["<s>"] * (n - 1) + tokens + ["</s>"] * (n - 1)
        # for token, pos in nltk.pos_tag(tokens):
        #   if pos not in pos_to_token:
        #     pos_to_token[pos] = {}
        #   pos_to_token[pos][token] = pos_to_token[pos].get(token, 0) + 1

        # tokens = [pos for token, pos in nltk.pos_tag(tokens)]
        # # print(tokens)
        for i in range(len(tokens) - n + 1):
            prev = tuple(tokens[i:i+n-1])
            if prev not in transitions:
                transitions[prev] = Counter()
            nxt = tokens[n+i-1]
            transitions[prev][nxt] += 1

    # transform the counts to probabilities
    for prev_key in transitions:
        total = sum(transitions[prev_key].values())
        for nxt_key in transitions[prev_key]:
            transitions[prev_key][nxt_key] /= total
        transitions[prev_key] = dict(transitions[prev_key])

    # print(pos_to_token)
    # for pos in pos_to_token.keys():
    #   sum_ = sum(pos_to_token[pos].values())
    #   pos_to_token[pos] = {token: prob/sum_ for token, prob in pos_to_token[pos].items()}
      
    return transitions#, pos_to_token


def main():

    # print("my name is geoff. it's morbin time.")

    with open('data.json') as f:
        data = json.load(f)

    text = []
    for person in data:
        text.append(person["Last Statement"])
    # NOTE: there are 42306 summaries in the file, but using all of them will
    #       make your code slow. When you are programming and debugging, 
    #       I recommend using num_reviews = 100, but you can increase it to 
    #       42306 when you want to run generation
    # 
    #       You can also use a loop to generate many plots in a row, which will
    #       mean that you don't need to compute probabilites every time! 
    num_reviews = 1000
    
    # this reads the reviews as a pandas dataframe and converts it to a list of strings. don't edit this part
    # unless you get to the "Children's/Family or Horror?" bonus task!
    # we print a few summaries so you can see what this list looks like
    summaries = text
    # print(summaries[:2], "\n\n\n\n")

    transitions = []
    for i in range(1, 6): # 1,6 for 5-grams
    #if i could fall into the sky, do you think time would pass us by 
    # because you know i'd walk a thousand miles 
    #if i could just see you
    #if i could just hold you
    # tonight
      transitions.append(ngram_transitions(summaries, i))
    
    # pos_to_token = transitions[1]
    # transitions = transitions[0]
    # print(transitions.keys())
    # POS_tokens = (pos for token, pos in nltk.pos_tag())
    # return 
    results = ['<s>', '<s>', '<s>', '<s>'] # 4 <s> for 5 gram
    while results[-1] != '</s>':
      for i in [3, 2, 1, 0]: # 3 2 1 0 for 5 gram
        last = []
        for j in range(i, 0, -1):
          last.append(results[-j])

        if tuple(last) in transitions[i]:
          tokens = list(transitions[i][tuple(last)].keys())
          weights = list(transitions[i][tuple(last)].values())
          nxt = 'None'
          while nxt == 'None':
            nxt = np.random.choice(a = tokens, p = weights)
          results.append(nxt)
          break
    prev = None
    for i in results:
        if i in ['<s>', '</s>']:
            continue
      # x = np.random.choice(a = list(pos_to_token[i].keys()), p = list(pos_to_token[i].values()))
        punctuation = [',', '.', '?', '!', ':', ';', '"', '\'', '\u2019', '-']
        if i in punctuation or prev is None or prev in ['\'', '\u2019', '-']:
            print(i, end='')
        else:
            print(' '+i, end = '')
        prev = i
if __name__ == "__main__":
    main()

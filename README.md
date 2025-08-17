# Texas Death Row Last Statements Analysis

A comprehensive natural language processing project that analyzes the final statements of executed death row inmates in Texas from 1982-2017.

## Overview

This project scrapes, processes, and analyzes the last statements made by individuals executed by the Texas Department of Criminal Justice (TDCJ). Using advanced NLP techniques, it identifies patterns, topics, emotions, and linguistic characteristics in these final words to support research in criminal justice, forensic linguistics, and death penalty studies.

## Features

- **Data Collection**: Automated scraping of TDCJ execution records and individual last statements
- **Topic Modeling**: Latent Dirichlet Allocation (LDA) to identify 5 main thematic topics
- **Text Generation**: N-gram language models to generate synthetic statements based on learned patterns
- **Emotional Analysis**: VAD (Valence-Arousal-Dominance) scoring for emotional content analysis
- **Temporal Analysis**: Visualization of topic distribution across different time periods
- **Demographic Analysis**: Comprehensive data on age, race, education, and crime details

## Data Sources

- **Primary Data**: Texas Department of Criminal Justice execution records
- **VAD Lexicon**: Valence-Arousal-Dominance emotional scoring database
- **Execution Records**: 500+ documented executions with complete demographic and statement data

## Technical Implementation

### Core Technologies
- **Python 3.x**
- **Natural Language Processing**: NLTK, spaCy
- **Machine Learning**: scikit-learn, Gensim
- **Data Processing**: pandas, BeautifulSoup
- **Visualization**: matplotlib, numpy

### Key Algorithms
- **LDA Topic Modeling**: 5-topic model with 1000 iterations
- **N-gram Language Models**: 1-5 gram Markov chain text generation
- **Emotional Classification**: Cosine similarity-based emotion mapping
- **Text Preprocessing**: Tokenization, lemmatization, stop-word removal

## Usage

Run the main analysis scripts to process the data:

```bash
python data_parser.py      # Collect execution data
python model.py            # Perform topic modeling
python statement_generator.py  # Generate synthetic statements
python vad_scores.py       # Analyze emotional content
python topic_distribution.py   # Create temporal visualizations
```

## Research Applications

- **Criminal Justice Research**: Pattern analysis in final statements
- **Forensic Linguistics**: Linguistic evolution and style analysis
- **Death Penalty Studies**: Emotional and thematic content analysis
- **Behavioral Science**: Understanding psychological states before execution
- **Historical Analysis**: Temporal trends in execution statements

## Data Privacy & Ethics

This project analyzes publicly available government records for academic research purposes. All data is sourced from official TDCJ publications and is used in accordance with research ethics guidelines. The project aims to contribute to understanding of criminal justice systems while respecting the sensitive nature of the subject matter.

## Disclaimer

This project analyzes sensitive subject matter related to capital punishment. The analysis is conducted for academic research purposes only and does not take positions on the death penalty or related policy issues.

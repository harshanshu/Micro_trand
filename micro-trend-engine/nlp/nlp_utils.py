import re
import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.sentiment import SentimentIntensityAnalyzer
from sklearn.feature_extraction.text import TfidfVectorizer

# Download NLTK data (run once)
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('vader_lexicon')

# Initialize sentiment analyzer
sia = SentimentIntensityAnalyzer()

def preprocess_text(text):
    """Clean and preprocess text."""
    # Remove URLs, mentions, hashtags (but keep hashtag text)
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'#', '', text)  # Remove # but keep word
    # Remove punctuation and lowercase
    text = re.sub(r'[^\w\s]', '', text).lower()
    return text

def tokenize_and_remove_stopwords(text):
    """Tokenize text and remove stopwords."""
    tokens = word_tokenize(text)
    stop_words = set(stopwords.words('english'))
    filtered_tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
    return filtered_tokens

def extract_keywords(text, top_n=10):
    """Extract top keywords using TF-IDF."""
    vectorizer = TfidfVectorizer(max_features=top_n, stop_words='english')
    tfidf_matrix = vectorizer.fit_transform([text])
    feature_names = vectorizer.get_feature_names_out()
    scores = tfidf_matrix.toarray()[0]
    keywords = sorted(zip(feature_names, scores), key=lambda x: x[1], reverse=True)
    return [kw[0] for kw in keywords]

def analyze_sentiment(text):
    """Analyze sentiment of text."""
    scores = sia.polarity_scores(text)
    return scores['compound']  # -1 to 1

def extract_hashtags(text):
    """Extract hashtags from text."""
    hashtags = re.findall(r'#\w+', text)
    return hashtags

def expand_domain_keywords(query):
    """Expand domain keywords based on common related terms."""
    domain_expansions = {
        'technology': ['tech', 'innovation', 'software', 'hardware', 'ai', 'artificial intelligence', 'machine learning', 'coding', 'programming'],
        'sports': ['football', 'basketball', 'soccer', 'tennis', 'baseball', 'athletics', 'games', 'competition'],
        'politics': ['government', 'election', 'policy', 'democracy', 'vote', 'campaign', 'president', 'congress'],
        'health': ['medical', 'wellness', 'fitness', 'disease', 'treatment', 'doctor', 'hospital', 'nutrition'],
        'entertainment': ['movies', 'music', 'celebrity', 'hollywood', 'netflix', 'streaming', 'tv', 'film'],
        'finance': ['money', 'investment', 'stock', 'market', 'economy', 'banking', 'crypto', 'bitcoin'],
        'education': ['school', 'university', 'learning', 'student', 'teacher', 'course', 'degree', 'knowledge'],
        'environment': ['climate', 'green', 'sustainability', 'eco', 'nature', 'pollution', 'renewable', 'energy'],
        'food': ['cooking', 'recipe', 'restaurant', 'diet', 'nutrition', 'cuisine', 'meal', 'eat'],
        'travel': ['vacation', 'tourism', 'destination', 'flight', 'hotel', 'adventure', 'explore']
    }
    
    query_lower = query.lower()
    expanded = [query_lower]
    
    for domain, keywords in domain_expansions.items():
        if domain in query_lower or any(kw in query_lower for kw in keywords):
            expanded.extend(keywords)
            break
    
    # Add synonyms and related terms
    if 'ai' in query_lower or 'artificial intelligence' in query_lower:
        expanded.extend(['ml', 'machine learning', 'neural network', 'deep learning'])
    elif 'crypto' in query_lower or 'bitcoin' in query_lower:
        expanded.extend(['blockchain', 'ethereum', 'defi', 'nft'])
    
    return list(set(expanded))  # Remove duplicates
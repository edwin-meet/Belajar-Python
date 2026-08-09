# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')

"""
============================================
NLP - Natural Language Processing
============================================
Jalankan: python 04_nlp_transformers.py
Instalasi: pip install transformers spacy nltk
           python -m spacy download pt_core_news_sm
"""

import numpy as np

print("=" * 55)
print("   🧠 NLP - Natural Language Processing")
print("=" * 55)

# ============================================
# 1. TOKENIZATION & TEXT PREPROCESSING (NLTK-style)
# ============================================

print("\n" + "=" * 45)
print("[1] TOKENIZATION - Memecah Teks ke Kata-kata")
print("=" * 45)

text = "Python adalah bahasa pemrograman yang sangat populer di dunia!"
text_en = "Natural Language Processing is amazing and powerful!"

# Simple tokenization (tanpa NLTK untuk demo cepat)
import re

def tokenize(text):
    """Tokenisasi sederhana menggunakan regex"""
    # Hapus tanda baca, split ke kata-kata
    tokens = re.findall(r'\b\w+\b', text.lower())
    return tokens

tokens_id = tokenize(text)
tokens_en = tokenize(text_en)

print(f"\n📌 Teks Indonesia:")
print(f"   Original: {text}")
print(f"   Tokens:   {tokens_id}")
print(f"   Jumlah:   {len(tokens_id)} kata")

print(f"\n📌 Teks English:")
print(f"   Original: {text_en}")
print(f"   Tokens:   {tokens_en}")
print(f"   Jumlah:   {len(tokens_en)} kata")

# Stop words removal (kata-kata umum yang tidak bermakna)
stopwords_id = {'yang', 'di', 'dan', 'adalah', 'sebuah', 'untuk', 'dengan', 'ini'}
filtered_id = [w for w in tokens_id if w not in stopwords_id]

print(f"\n📌 Stop Words Removal (Indonesia):")
print(f"   Stop words: {stopwords_id}")
print(f"   Before:     {len(tokens_id)} kata")
print(f"   After:      {len(filtered_id)} kata → {filtered_id}")

# Stemming sederhana (untuk bahasa Indonesia)
def stem_indonesian(word):
    """Stemming sangat sederhana (hapus suffix umum)"""
    suffixes = ['kan', 'kan', 'nya', 'ny', 'lah', 'kah', 'pun']
    for suffix in suffixes:
        if word.endswith(suffix) and len(word) > 4:
            return word[:-len(suffix)]
    return word

stemmed = [stem_indonesian(w) for w in filtered_id]
print(f"\n📌 Stemming (sederhana):")
print(f"   Original: {filtered_id}")
print(f"   Stemmed:  {stemmed}")

# ============================================
# 2. TEXT STATISTICS & ANALYSIS
# ============================================

print("\n" + "=" * 45)
print("[2] TEXT STATISTICS - Analisis Teks")
print("=" * 45)

corpus = [
    "Python adalah bahasa pemrograman yang populer",
    "Machine learning bagian dari artificial intelligence",
    "Deep learning menggunakan neural network berlapis",
    "Natural language processing memproses teks manusia",
    "Computer vision memungkinkan komputer melihat gambar"
]

# Gabungkan semua teks
all_text = ' '.join(corpus)
all_tokens = tokenize(all_text)

# Frequency distribution (seberapa sering kata muncul)
from collections import Counter
freq_dist = Counter(all_tokens)

print(f"\n📌 Corpus Statistics:")
print(f"   Total sentences: {len(corpus)}")
print(f"   Total words:     {len(all_tokens)}")
print(f"   Unique words:    {len(freq_dist)}")
print(f"   Avg words/sent:  {len(all_tokens)/len(corpus):.1f}")

# Top 10 kata paling sering muncul
print(f"\n📌 Top 10 Kata Paling Sering:")
for i, (word, count) in enumerate(freq_dist.most_common(10)):
    bar_len = int(count * 5)
    bar = '█' * bar_len
    print(f"   {i+1:2d}. {word:<15} : {count:>2}x |{bar}")

# ============================================
# 3. TF-IDF - Term Frequency-Inverse Document Frequency
# ============================================

print("\n" + "=" * 45)
print("[3] TF-IDF - Bobot Kata per Dokumen")
print("=" * 45)

def compute_tfidf(documents):
    """Hitung TF-IDF manual (tanpa sklearn untuk demo edukatif)"""
    import math

    # Tokenize semua dokumen
    tokenized = [tokenize(doc) for doc in documents]

    n_docs = len(tokenized)

    # Hitung DF (Document Frequency) untuk setiap kata
    df = Counter()
    for tokens in tokenized:
        unique_tokens = set(tokens)
        for token in unique_tokens:
            df[token] += 1

    # Hitung TF-IDF untuk setiap dokumen
    tfidf_scores = []
    for tokens in tokenized:
        tf = Counter(tokens)
        doc_tfidf = {}
        for word, count in tf.items():
            tf_val = count / len(tokens)
            idf_val = math.log(n_docs / df[word]) + 1  # Smooth IDF
            doc_tfidf[word] = round(tf_val * idf_val, 4)
        tfidf_scores.append(doc_tfidf)

    return tfidf_scores

tfidf_results = compute_tfidf(corpus)

print(f"\n📌 TF-IDF Scores per Dokumen:")
for i, (doc, scores) in enumerate(zip(corpus, tfidf_results)):
    # Sort by score descending
    top_words = sorted(scores.items(), key=lambda x: x[1], reverse=True)[:5]
    print(f"\n   Dokumen {i+1}:")
    print(f"   Text: \"{doc[:50]}...\"")
    print(f"   Top 5 words (TF-IDF):")
    for word, score in top_words:
        bar_len = int(score * 20)
        bar = '█' * max(bar_len, 1)
        print(f"     {word:<15} : {score:.4f} |{bar}")

# ============================================
# 4. N-GRAMS - Sequences of Words
# ============================================

print("\n" + "=" * 45)
print("[4] N-GRAMS - Sequences Kata")
print("=" * 45)

def generate_ngrams(text, n):
    """Generate n-grams dari teks"""
    tokens = tokenize(text)
    return [' '.join(tokens[i:i+n]) for i in range(len(tokens) - n + 1)]

sample_text = "Python adalah bahasa pemrograman yang sangat populer untuk machine learning"

for n in [1, 2, 3]:
    ngrams = generate_ngrams(sample_text, n)
    print(f"\n📌 {n}-grams ({len(ngrams)} total):")
    for ng in ngrams[:5]:  # Tampilkan 5 pertama
        print(f"   '{ng}'")
    if len(ngrams) > 5:
        print(f"   ... dan {len(ngrams)-5} lainnya")

# ============================================
# 5. SENTIMENT ANALYSIS (Rule-based)
# ============================================

print("\n" + "=" * 45)
print("[5] SENTIMENT ANALYSIS - Analisis Sentimen")
print("=" * 45)

# Kamus sentimen sederhana (Bahasa Indonesia)
positive_words = {
    'bagus', 'baik', 'hebat', 'luar biasa', 'senang', 'suka',
    'populer', 'menarik', 'seru', 'mantap', 'keren', 'powerful',
    'amazing', 'great', 'excellent', 'wonderful'
}

negative_words = {
    'buruk', 'jelek', 'biasa saja', 'bosan', 'tidak suka',
    'mahal', 'lambat', 'sulit', 'ribet', 'payah', 'lemah',
    'bad', 'poor', 'terrible', 'awful'
}

def analyze_sentiment(text):
    """Analisis sentimen sederhana (rule-based)"""
    tokens = tokenize(text)
    pos_count = sum(1 for t in tokens if t in positive_words)
    neg_count = sum(1 for t in tokens if t in negative_words)

    score = pos_count - neg_count
    total = pos_count + neg_count

    if total == 0:
        return 'Netral', 0.0, pos_count, neg_count

    ratio = score / total
    if ratio > 0.3:
        label = 'Positif'
    elif ratio < -0.3:
        label = 'Negatif'
    else:
        label = 'Netral'

    return label, ratio, pos_count, neg_count

# Test sentimen
test_sentences = [
    "Python itu sangat bagus dan powerful untuk machine learning!",
    "Belajar coding itu sulit dan ribet sekali",
    "Deep learning adalah teknologi yang menarik dan luar biasa",
    "Laptop saya lambat dan mahal"
]

print(f"\n📌 Hasil Analisis Sentimen:")
for sentence in test_sentences:
    label, score, pos, neg = analyze_sentiment(sentence)
    emoji = {'Positif': '😊', 'Negatif': '😞', 'Netral': '😐'}[label]

    bar_pos = '█' * pos
    bar_neg = '▓' * neg

    print(f"\n   {emoji} \"{sentence[:45]}...\"")
    print(f"      Sentimen:  {label} (score: {score:+.2f})")
    print(f"      Positive:  {pos} |{bar_pos}")
    print(f"      Negative:  {neg} |{bar_neg}")

# ============================================
# 6. spaCy - NLP Praktis
# ============================================

print("\n" + "=" * 45)
print("[6] spaCy - Named Entity Recognition (NER)")
print("=" * 45)

try:
    import spacy
    nlp = spacy.load("pt_core_news_sm")

    # Proses teks dalam English (model yang kita load)
    text_spacy = "Apple was founded by Steve Jobs in Cupertino, California in 1976."
    doc = nlp(text_spacy)

    print(f"\n📌 Text: {text_spacy}")

    # Tokenization & POS Tagging
    print(f"\n📌 Tokenization & POS Tags:")
    print(f"   {'Token':<12} | {'POS':<10} | {'Dependency':<15}")
    print(f"   {'-'*40}")
    for token in doc[:12]:  # First 12 tokens
        print(f"   {token.text:<12} | {token.pos_:<10} | {token.dep_:<15}")

    # Named Entity Recognition (NER)
    print(f"\n📌 Named Entities:")
    for ent in doc.ents:
        print(f"   '{ent.text}' → {ent.label_} ({spacy.explain(ent.label_)})")

    # Dependency parsing visualization (text-based)
    print(f"\n📌 Dependency Parsing (simplified):")
    root = [t for t in doc if t.head == t][0]
    print(f"   Root: '{root.text}' ({root.pos_})")

except ImportError:
    print(f"\n💡 spaCy belum terinstall. Install dengan:")
    print(f"   pip install spacy")
    print(f"   python -m spacy download pt_core_news_sm")

# ============================================
# 7. TRANSFORMERS - Hugging Face Pipeline
# ============================================

print("\n" + "=" * 45)
print("[7] TRANSFORMERS - Hugging Face Pipelines")
print("=" * 45)

try:
    from transformers import pipeline

    # Sentiment Analysis (model kecil, cepat download)
    print(f"\n📌 Loading sentiment analysis model...")
    classifier = pipeline('sentiment-analysis', model='distilbert-base-uncased-finetuned-sst-2-english')

    test_texts = [
        "Python is absolutely amazing for data science!",
        "The code was buggy and hard to debug.",
        "Machine learning is transforming the world."
    ]

    print(f"\n📌 Sentiment Analysis Results:")
    for text in test_texts:
        result = classifier(text)[0]
        label, score = result['label'], result['score']
        emoji = '😊' if label == 'POSITIVE' else '😞'

        bar_len = int(score * 30)
        bar = '█' * bar_len + '░' * (30 - bar_len)

        print(f"\n   {emoji} \"{text[:45]}...\"")
        print(f"      Label:    {label}")
        print(f"      Score:    {score:.3f} |{bar}|")

except Exception as e:
    print(f"\n💡 Transformers error: {str(e)[:100]}")
    print(f"   Install dengan: pip install transformers")

# ============================================
# 8. TEXT SIMILARITY - Cosine Similarity
# ============================================

print("\n" + "=" * 45)
print("[8] TEXT SIMILARITY - Mengukur Kemiripan Teks")
print("=" * 45)

def text_to_vector(text, vocabulary):
    """Konversi teks ke vector (bag of words)"""
    tokens = tokenize(text)
    return [tokens.count(word) for word in vocabulary]

def cosine_similarity(vec1, vec2):
    """Hitung cosine similarity antara dua vector"""
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = sum(a ** 2 for a in vec1) ** 0.5
    norm2 = sum(b ** 2 for b in vec2) ** 0.5
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot_product / (norm1 * norm2)

# Dokumen-dokumen untuk dibandingkan
documents = [
    "Python adalah bahasa pemrograman yang populer",
    "Java juga merupakan bahasa pemrograman yang populer",
    "Machine learning menggunakan algoritma statistik"
]

# Buat vocabulary dari semua dokumen
all_tokens_list = [tokenize(doc) for doc in documents]
vocabulary = list(set(t for tokens in all_tokens_list for t in tokens))[:15]  # Limit vocab

print(f"\n📌 Vocabulary ({len(vocabulary)} words): {vocabulary[:8]}...")

# Hitung similarity antar dokumen
from itertools import combinations

print(f"\n📌 Cosine Similarity Matrix:")
pairs = list(combinations(range(len(documents)), 2))
for i, j in pairs:
    vec_i = text_to_vector(documents[i], vocabulary)
    vec_j = text_to_vector(documents[j], vocabulary)
    sim = cosine_similarity(vec_i, vec_j)

    bar_len = int(sim * 30)
    bar = '█' * max(bar_len, 1) + '░' * (30 - max(bar_len, 1))

    print(f"\n   Doc {i+1} ↔ Doc {j+1}:")
    print(f"   Similarity: {sim:.4f} |{bar}|")
    if sim > 0.5:
        print(f"   → Teks mirip (shared vocabulary)")
    else:
        print(f"   → Teks berbeda topik")

# ============================================
# RINGKASAN
# ============================================

print("\n" + "=" * 45)
print("📝 RINGKASAN - NLP Pipeline")
print("=" * 45)

summary = """
NLP Workflow Umum:
1. Tokenization    → Pecah teks ke kata-kata/token
2. Preprocessing   → Lowercase, hapus tanda baca, stop words
3. Stemming/Lemmatization → Kembalikan ke akar kata
4. Feature Extraction → TF-IDF, Word Embeddings (Word2Vec, BERT)
5. Modeling       → Classification, NER, Translation, Generation

Teknik NLP Modern:
• Rule-based     → Kamus + regex (cepat, sederhana)
• TF-IDF         → Bobot kata berdasarkan frekuensi
• Word Embedding → Vector representation (Word2Vec, GloVe)
• Transformers   → BERT, GPT (state-of-the-art!)

Hugging Face Pipelines:
• sentiment-analysis     → Positif/Negatif
• text-classification    → Multi-class classification
• ner                    → Named Entity Recognition
• question-answering     → QA dari konteks
• translation            → Terjemahan bahasa
• text-generation        → Generate teks (GPT)
• summarization          → Ringkasan otomatis

Tips:
• Gunakan model pre-trained untuk hasil terbaik dengan data sedikit
• Fine-tune pada domain spesifik untuk akurasi lebih tinggi
• Perhitungkan compute cost: BERT base vs large vs distilbert
"""

print(summary)

print("=" * 45)
print("   ✅ NLP Demo Selesai!")
print("=" * 45)

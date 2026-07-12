import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from utils.preprocess import clean_text

class FAQChatbot:
    def __init__(self, faq_path="faqs.json"):
        with open(faq_path, "r", encoding="utf-8") as f:
            self.faqs = json.load(f)

        self.questions = [faq["question"] for faq in self.faqs]
        self.answers = [faq["answer"] for faq in self.faqs]

        # Preprocess all FAQ questions once at startup
        self.cleaned_questions = [clean_text(q) for q in self.questions]

        self.vectorizer = TfidfVectorizer()
        self.question_vectors = self.vectorizer.fit_transform(self.cleaned_questions)

    def get_best_match(self, user_query, threshold=0.3):
        """Returns (answer, matched_question, similarity_score)."""
        cleaned_query = clean_text(user_query)
        query_vector = self.vectorizer.transform([cleaned_query])

        similarities = cosine_similarity(query_vector, self.question_vectors)[0]
        best_idx = similarities.argmax()
        best_score = similarities[best_idx]

        if best_score < threshold:
            return (
                "I'm sorry, I couldn't find a confident match for that question. "
                "Could you rephrase it or ask something else about admissions?",
                None,
                best_score
            )

        return self.answers[best_idx], self.questions[best_idx], best_score
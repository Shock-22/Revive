from transformers import pipeline

class DisasterClassifier:
    def __init__(self):
        # Using a DistilBERT model fine-tuned on MNLI for zero-shot classification
        # This allows us to classify text into arbitrary categories without specific training
        print("Loading BERT-based model for classification...")
        self.classifier = pipeline(
            "zero-shot-classification", 
            model="typeform/distilbert-base-uncased-mnli"
        )
        self.candidate_labels = [
            "Earthquake", 
            "Flood", 
            "Cyclone", 
            "Landslide", 
            "Tsunami", 
            "Fire", 
            "Heatwave", 
            "Drought",
            "Other"
        ]

    def classify(self, text):
        """
        Classifies the given text into one of the disaster categories.
        Returns the predicted label and the confidence score (Bert score).
        """
        if not text or not isinstance(text, str):
            return {"label": None, "score": 0.0}

        try:
            result = self.classifier(text, self.candidate_labels)
            
            # The result contains 'labels' and 'scores' sorted by score (descending)
            top_label = result['labels'][0]
            top_score = result['scores'][0]

            return {
                "label": top_label,
                "score": top_score,
                "all_scores": dict(zip(result['labels'], result['scores']))
            }
        except Exception as e:
            print(f"Error during classification: {e}")
            return {"label": None, "score": 0.0}

if __name__ == "__main__":
    # Test the model
    bert_model = DisasterClassifier()
    
    test_texts = [
        "Massive earthquake of magnitude 7.5 shook the region.",
        "Heavy rains caused flooding in the downtown area.",
        "The cyclone is approaching the coast with high speeds.",
        "Landslide blocked the national highway.",
        "A normal day with clear skies."
    ]

    print("\nTesting Disaster Classification:")
    for text in test_texts:
        result = bert_model.classify(text)
        print(f"\nText: {text}")
        print(f"Prediction: {result['label']}")
        print(f"Confidence (Bert Score): {result['score']:.4f}")

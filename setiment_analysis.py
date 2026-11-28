import dotenv
import os 
from openai import OpenAI
from transformers import pipeline

dotenv.load_dotenv()

class Analyzer:
    def __init__(self):
        self.classifier = pipeline("zero-shot-classification", model="typeform/distilbert-base-uncased-mnli")
        self.messages = [{
                            "role": "system",
                            "content": "Classify the sentiment of the text as positive, negative or neutral"
                        }]

    def sentiment_analysis(self, text):

        labels=['positive', 'negative', 'neutral']

        result = self.classifier(text, candidate_labels=labels)

        return result



def main():
    analyzer = Analyzer()
    sentiment = analyzer.sentiment_analysis("average product")
    print(sentiment)

if __name__ == "__main__":
    main()
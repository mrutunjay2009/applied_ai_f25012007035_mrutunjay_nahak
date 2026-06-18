from transformers import pipeline
a= pipeline("document-question-answering",model="distilbert-base-cased-distilled-squad")
result = a({
    "question":"What is the capital of France?",
    "context":"Paris is the capital and most populous city of France."
})
print(result)
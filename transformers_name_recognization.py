from transformers import pipeline
ner= pipeline("ner",model="dslim/bert-base-NER")
text = "My name is John and I live in india"
result = ner(text)
print(result) 


from transformers import pipeline
generator = pipeline("text-generation",model="gpt2")
result = generator(
    "artificial intelligence in",
    max_length=50,
    num_return_sequences=1
)
print(result)

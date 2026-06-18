from transformers import pipeline
summarizer = pipeline("summarization",model="facebook/bart-large-cnn")
text = """
artificial intelligence (AI) is a branch of computer science that aims to create machines capable of performing tasks that typically require human intelligence. These tasks include learning, reasoning, problem-solving, understanding natural language, and perception. AI can be categorized into narrow AI, which is designed for specific tasks, and general AI, which has the potential to perform any intellectual task that a human can do. The development of AI has led to advancements in various fields such as healthcare, finance, transportation, and entertainment, transforming the way we live and work.
"""
result = summarizer(text, max_length=50, min_length=25, do_sample=False)
print(result)
    
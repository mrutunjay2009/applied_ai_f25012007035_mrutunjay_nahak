from google import genai

client = genai.Client(api_key="AQ.Ab8RN6J0qbe50-7D3WMAwAz3DNhc9vavOU3VSpcEzbuEJIUlsQ")

while True:
    user = input("You: ")

    if user.lower() == "exit":
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user
    )

    print("Gemini:",response.text)
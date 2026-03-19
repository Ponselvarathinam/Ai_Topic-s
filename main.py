from google import genai      #gemini ai use panna sdk import pannurom
from google.genai import types #gemini setting apro tool use panna types import pannurom

client = genai.Client(api_key="AIzaSyChWYaeDuE5cLbErHo1pdZnRiAFMUmQm-A") #genai.client() → gemini connection create pannum

while True:
    q = input("\nQuestion: ")

    if q.lower() in ["exit", "quit"]:
        break
#response = client.models.generate_content(model="gemini-1.5-flash", contents=f"Answer the question in 1 or 2 lines only. Question: {q}")
    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=f"""
        Answer the question in 1 or 2 lines only.
        Give exact models and price if asking about products or cars.
        Do NOT explain.
        Do NOT write paragraph.
        Question: {q}
        """,
        config=types.GenerateContentConfig(
            tools=[types.Tool(google_search=types.GoogleSearch())]
        )
    )
    print("\nExact Answer:")
    if response.text:
        print(response.text.strip())
    else:
        print("No exact answer found.")

    if response.candidates:
        grounding = response.candidates[0].grounding_metadata if response.candidates else None

        if grounding and grounding.grounding_chunks:

            count = 1

            for chunk in grounding.grounding_chunks:

                if chunk.web:
                    print(f"\nResult {count}:")
                    print("Title:", chunk.web.title)
                    print("Website:", chunk.web.uri.split('/')[2])
                    print("URL:", chunk.web.uri)
                    print("Snippet:", chunk.web.snippet)
                    print("-" * 50)

                    count += 1

        else:
            print("\nNo sources found.")


    
#AIzaSyChWYaeDuE5cLbErHo1pdZnRiAFMUmQm-A


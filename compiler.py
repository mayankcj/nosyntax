from sys import argv as ar
from google import genai
from info import API_KEY, MODEL_NAME

try:
    client = genai.Client(api_key=API_KEY)
    
except Exception as e:
    print(f"Client Initialization Failed: {e}")
    exit()

def compile(f):

    userPrompt = f.read()

    instructions = "Generate only working Python code. Do NOT include markdown, comments, explanations, or language labels. Return pure Python code only."

    prompt = userPrompt + "\n \n" + instructions

    # print(f"Sending prompt to model: {MODEL_NAME}")

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt
        ).text

        with open(f.name.replace(".nosyn", "") + ".py", "w") as g:
            g.write(response)

    except Exception as e:
        print(f"\nAn error occurred during the API call: {e}")
        print("Please double-check that your API key is correct and still active.")

if len(ar) > 1:
    with open(ar[1], "r") as f:
        compile(f)
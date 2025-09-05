# from openai import OpenAI

# client = OpenAI(
#   api_key="OPENAI_KEY_REMOVED"
# )

# response = client.responses.create(
#   model="gpt-4o-mini",
#   input="write a haiku about ai",
#   store=True,
# )

# print(response.output_text)


from langchain_openai import OpenAI
from dotenv import load_dotenv


load_dotenv()
# client = OpenAI(api_key="OPENAI_KEY_REMOVED")

llm  = OpenAI(model_name="gpt-4o-mini", temperature=0)
result = llm.invoke(messages=[{"role": "user", "content": "Hello, GPT!"}])
# response = client.chat.completions.create(
#     model="gpt-4o-mini",  # or the latest available model
#     messages=[{"role": "user", "content": "Hello, GPT!"}]
# ) 

print(result)
# print(response.choices[0].message.content)

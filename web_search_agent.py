import os
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain.prompts import ChatPromptTemplate
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.vectorstores import FAISS
from langchain.chains import LLMChain
from langchain.docstore.document import Document
from dotenv import load_dotenv
import pandas as pd

load_dotenv()
# -------- Setup --------

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")

search_tool = DuckDuckGoSearchRun()

# -------- Step 1: Collect Knowledge (One-time setup) --------
def build_fair_housing_vectorstore(out_dir="./fair_housing_store"):
    query = "Fair Housing rules site:.gov"
    search_results = search_tool.run(query)

    # Wrap results into LangChain Documents
    docs = [Document(page_content=search_results, metadata={"source": "duckduckgo"})]

    # Embed and save to FAISS
    vectorstore = FAISS.from_documents(docs, embeddings)
    vectorstore.save_local(out_dir)

    return out_dir

# -------- Step 2: Compliance Judge --------
def judge_violation(field_text, out_dir="./fair_housing_store"):
    # Load knowledge
    vectorstore = FAISS.load_local(out_dir, embeddings, allow_dangerous_deserialization=True)
    retrieved = vectorstore.similarity_search("fair housing rules violations", k=2)

    # Build expert prompt
    rules_summary = "\n".join([r.page_content for r in retrieved])

    prompt_template = ChatPromptTemplate.from_template("""
You are an expert MLS Compliance Officer specialized in Fair Housing rules.

Here are some Fair Housing rules for reference:
{rules}

Now, evaluate the following MLS listing field:
"{field_text}"

Question: Does this text violate any Fair Housing rules?  
Return your answer in JSON with fields:
- violation: true/false
- reason: short explanation
- referenced_rule: which rule applies (if any)
    """)

    chain = LLMChain(llm=llm, prompt=prompt_template)

    result = chain.run({
        "rules": rules_summary,
        "field_text": field_text
    })

    return result


# -------- Example Run --------
if __name__ == "__main__":
    # Step 1: Run once to build knowledge base
    # build_fair_housing_vectorstore()

    # Step 2: Judge a listing field
    # listing_field = "Great neighborhood, perfect for young white families."
    df = pd.read_csv('data/fair_housing_violation_data/only_remarks_violation_data.csv')
    for index, row in df.iterrows():
        listing_field = row['Remarks']
        print(f"\nEvaluating listing field: {listing_field}")
        judgment = judge_violation(listing_field)
        df.loc[index, 'LLM_Judgment'] = judgment

    df.to_csv('data/fair_housing_violation_data/only_remarks_violation_data_with_judgment.csv', index=False)
    # print("\nCompliance Judgment:\n", judgment)
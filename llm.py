from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek/deepseek-r1:free",
    temperature=0.7,
    openai_api_key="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",
    base_url="https://openrouter.ai/api/v1"
)

response = llm.invoke("Explain the difference between AI and ML in one sentence.")
print(response.content)








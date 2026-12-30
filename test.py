from config.llm import llm

response = llm.invoke(
    "Explain multi-agent systems in three sentences."
)

print(response.content)
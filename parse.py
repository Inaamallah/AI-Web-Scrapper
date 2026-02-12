from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

model = OllamaLLM(model="llama3.2:1b")
template = (
    "You are tasked with extracting specific information from the following text content: {dom_content}. "
    "Please follow these instructions carefully: \n\n"
    "1. **Extract Information:** Only extract the information that directly matches the provided description: {description}. "
    "2. **No Extra Content:** Do not include any additional text, comments, or explanations in your response. "
    "3. **Empty Response:** If no information matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output should contain only the data that is explicitly requested, with no other text."
)

def extract_information(content,description):
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model
    results = []
    for i,chunk in enumerate(content,start=1):
        response = chain.invoke({"dom_content": chunk, "description": description})
        print(f"Batch {i} Response: {response}")
        results.append(response)
    return "\n".join(results)

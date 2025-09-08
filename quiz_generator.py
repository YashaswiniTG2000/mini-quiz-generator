from langchain.prompts import PromptTemplate
from langchain_ollama import ChatOllama

# 1. Load the Ollama model
llm = ChatOllama(model="llama3.2")

# 2. Create the prompt template
quiz_template = """
Generate {num_questions} quiz questions with answers on the topic: {topic}.
Provide each question followed by its answer in a clear format.
"""
prompt = PromptTemplate(
    input_variables=["num_questions", "topic"],
    template=quiz_template
)

# 3. Interactive loop
while True:
    topic_input = input("Enter a topic for the quiz (or type 'exit' to quit): ")
    if topic_input.lower() == "exit":
        print("Exiting Quiz Generator. Bye!")
        break
    
    num_input = input("How many questions do you want? (e.g., 3-5): ")
    
    # Fill the template
    final_prompt = prompt.format(
        num_questions=num_input,
        topic=topic_input
    )
    
    # Send to Ollama
    response = llm.invoke(final_prompt)
    
    # Show the generated quiz
    print("\nGenerated Quiz:\n", response.content)
    print("-" * 50)
    
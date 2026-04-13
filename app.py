# from openai import OpenAI, AsyncOpenAI


# from datetime import datetime
# from agents.tracing import set_tracing_disabled

# from agents import Agent, OpenAIChatCompletionsModel, Runner,  ModelSettings

# set_tracing_disabled(True)
# def get_ollama_model():
#     client= AsyncOpenAI(
#         base_url="http://localhost:11434/v1",
#         api_key="ollama"
#     )
#     local_model=OpenAIChatCompletionsModel(
#         model="qwen2.5:3b",
#         openai_client=client
#     )
#     return local_model

# MODEl=get_ollama_model()

# def support_instructions(context, agent):
#     """Dynamic instructions that change based on current state."""
#     current_time = datetime.now().strftime("%Y-%m-%d %H:%M")
#     return f"""
#     You are an AI customer support agent for "CloudSync" — a SaaS platform.
#     Current time: {current_time}

#     YOUR WORKFLOW (follow this order):
#     1. Greet the customer professionally.
#     2. Look up their account using lookup_customer if they provide an email.
#     3. Understand their issue — search_knowledge_base for known solutions.
#     4. If it's a service issue, check_service_status to see if it's a known outage.
#     5. If you can solve it, provide the solution clearly.
#     6. If you can't solve it, create_ticket to escalate.
#     7. Always end with: "Is there anything else I can help with?"

#     YOUR RULES:
#     - Be empathetic, professional, and concise.
#     - If the customer is angry, acknowledge their frustration first.
#     - ALWAYS use tools to get real data — never make up information.
#     - For billing issues on Enterprise plans, always escalate (create a ticket).
#     - Include ticket ID when creating tickets.
#     """
# agent = Agent(
#     name="Ibrahim Mobile Traders",
#     instructions=support_instructions,
#     model=MODEl,
#     model_settings=ModelSettings(temperature=0.3, max_tokens=1000)
# )
# query = "Hi"
# result = Runner.run_sync(agent, query)
# print(result.final_output)






from openai import AsyncOpenAI, OpenAI
from agents import Runner, OpenAIChatCompletionsModel, Agent
from agents.tracing import set_tracing_disabled
set_tracing_disabled(True)

local_model=OpenAIChatCompletionsModel(
    model="qwen2.5:3b",
    openai_client=AsyncOpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama"
    )
)
agent=Agent(
    name="History Tutor",
    instructions="Give me authentic and relevant answer and also explain complete history?",
    model=local_model
)

result=Runner.run_streamed(agent,"Who is Quaid-e-Azam")
print(f" Turn1: {result.final_output}")

# new_input=result.to_input_list()+[{"role" : "user", "content":"Explain about their country"}]
# result=Runner.run_streamed(agent,new_input)
# print(f" Turn2: {result.final_output}")

# new_input=result.to_input_list()+[{"role" : "user", "content":"Explain also about their family and cause of death"}]
# result=Runner.run_sync(agent,new_input)
# print(f" Turn3: {result.final_output}")



# agent = Agent(name="Streamer", instructions="Explain briefly.")

# # Streaming — see tokens as they arrive
# result = Runner.run_streamed(agent, "What is machine learning in 2 sentences?")

# for event in result.stream_events():
#     if event.type == "raw_response_event" and hasattr(event.data, 'delta'):
#         print(event.data.delta, end="", flush=True)

# print(f"\n\n--- Final: {result.final_output}")
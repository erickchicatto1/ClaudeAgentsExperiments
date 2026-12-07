from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
model = "claude-haiku-4-5"

weather_tool = {
    "name": "get_weather",
    "description": "Get the current weather in a given location",
    "input_schema": {
        "type": "object",
        "properties": {
            "location": {"type": "string", "description": "City and state"},
        },
        "required": ["location"],
    },
}

def execute_tool(name,tool_input):
    if name == "get_weather":
        return f"Weather in {tool_input.get('location', 'unknown')}: 72°F"
    raise ValueError(f"Herramienta desconocida:{name}")

messages=[{"role": "user", "content": "What is the weather in Tlaquepaque?"}]

for i in range(10):
    response = client.messages.create(
        model = "claude-haiku-4-5",
        max_tokens = 1024,
        tools = [weather_tool],
        messages=messages,
    )

    if response.stop_reason != "tool_use":
        break

    #guardar lo que pidio claude
    messages.append({"role": "assistant", "content": response.content})

    #ejecutar cada herramienta pedida
    tool_results = []
    for block in response.content:
        if block.type == "tool_use":
            try:
                content, is_error = execute_tool(block.name,block.input),False
            except Exception as e:
                content,is_error = str(e),True
            tool_results.append({
                "type":"tool_result",
                "tool_use_id":block.id, #une el resultado con su peticion
                "content":content,
                "is_error":is_error,
            })

    #devolver todos los resultados en un solo mensaje user
    messages.append({"role":"user","content":tool_results})

for block in response.content:
    if block.type == "text":
        print(block.text)


if response.stop_reason != "end_turn":
    print(f"[Terminó con stop_reason={response.stop_reason}]")

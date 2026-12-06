from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()
model = "claude-haiku-4-5"

message = client.messages.create(
    model=model,
    max_tokens=100,
    messages=[{"role": "user", "content": "Hello, Claude"}],
)

#content es una lista de bloques; imprime solo los de texto
for block in message.content:
    if block.type == "text":
        print(block.text)


#por que se detuvo el modelo?
if message.stop_reason == "end_turn":
    print("[Respuesta completa]")
elif message.stop_reason == "max_tokens":
    print("[Respuesta corta : sube mas los tokens]")
elif message.stop_reason == "refusal":
    print("[El modelo rechazo la peticion]")
else:
    print(f"[stop_reason : {message.stop_reason}]")




import ollama
print("Testing connection to Ollama...")
print("Sending a message to llama3.2...\n")
response = ollama.chat(
 model="llama3.2",
 messages=[
 {
 "role": "user",
 "content": (
 "Say hello and confirm you are llama3.2 "
 "running locally on this machine."
 )
 }
 ]
)
print("Response from llama3.2:")
print(response["message"]["content"])
print("\nSetup complete! MeetPulse is ready to build.")

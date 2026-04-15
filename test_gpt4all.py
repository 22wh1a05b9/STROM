from gpt4all import GPT4All

model = GPT4All(
    model_name="qwen2-1_5b-instruct-q4_0.gguf",
    model_path="models",
    allow_download=False,
    device="cpu"   # 🔥 THIS LINE IS CRITICAL
)

print(model.generate("Explain Artificial Intelligence in one paragraph."))

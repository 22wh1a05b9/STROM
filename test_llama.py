from llama_cpp import Llama

llm = Llama(
    model_path="models/qwen2-1_5b-instruct-q4_0.gguf",
    n_ctx=2048,
    n_threads=4,
    verbose=False
)

prompt = "### Instruction:\nExplain Artificial Intelligence in simple words.\n\n### Response:\n"
out = llm(prompt, max_tokens=300)

print(out["choices"][0]["text"])

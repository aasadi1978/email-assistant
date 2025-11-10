from transformers import pipeline

class LocalHFClient:
    def __init__(self, model_name):
        self.generator = pipeline("text-generation", model=model_name, device_map="auto")

    class chat:
        class completions:
            @staticmethod
            def create(model, messages, max_tokens=512):
                prompt = "\n".join([f"{m['role']}: {m['content']}" for m in messages])
                output = LocalHFClient(model).generator(prompt, max_new_tokens=max_tokens)
                return {"choices": [{"message": {"content": output[0]["generated_text"]}}]}

# Usage
hf_client = LocalHFClient("HuggingFaceH4/zephyr-7b-beta")
response = hf_client.chat.completions.create(
    model="HuggingFaceH4/zephyr-7b-beta",
    messages=[{"role": "user", "content": "Hello, what’s new?"}]
)
print(response["choices"][0]["message"]["content"])

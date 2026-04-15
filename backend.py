import os
import dspy
import dsp
from gpt4all import GPT4All

from knowledge_storm.freshwiki_rm import FreshWikiRetriever
from knowledge_storm.storm_wiki.engine import (
    STORMWikiRunner,
    STORMWikiRunnerArguments,
    STORMWikiLMConfigs,
)

# ============================================================
# 1️⃣ LOCAL GPT4All MODEL (REPLACES OPENAI)
# ============================================================
# Path to your GPT4All .bin model
model_path = r"C:\Users\abhil\Downloads\storm\models\qwen2-1_5b-instruct-q4_0.gguf"

# Load GPT4All local model
lm = GPT4All(model_path, allow_download=False)

# Wrap GPT4All generate function to match dspy/dsp interface
class GPT4AllWrapper:
    def __init__(self, model):
        self.model = model

        # DSPy EXPECTS THIS
        self.kwargs = {
            "temperature": 0.7,
            "max_tokens": 1024,
        }

    def __call__(self, prompt, **kwargs):
        temperature = kwargs.get("temperature", self.kwargs["temperature"])
        max_tokens = kwargs.get("max_tokens", self.kwargs["max_tokens"])

        text = self.model.generate(
            prompt,
            max_tokens=max_tokens,
            temp=temperature,
        )

        return {
            "choices": [
                {
                    "text": text
                }
            ]
        }


wrapped_lm = GPT4AllWrapper(lm)

# ============================================================
# 2️⃣ CONFIGURE BOTH DSPy AND DSP
# ============================================================
dspy.settings.configure(lm=wrapped_lm)
dsp.settings.configure(lm=wrapped_lm)   # 🔥 FIXES "No LM is loaded"

# ============================================================
# 3️⃣ STORM LLM CONFIGS
# ============================================================
lm_configs = STORMWikiLMConfigs()

lm_configs.set_conv_simulator_lm(wrapped_lm)
lm_configs.set_question_asker_lm(wrapped_lm)
lm_configs.set_outline_gen_lm(wrapped_lm)
lm_configs.set_article_gen_lm(wrapped_lm)
lm_configs.set_article_polish_lm(wrapped_lm)

# ============================================================
# 4️⃣ RETRIEVER
# ============================================================
rm = FreshWikiRetriever(
    dataset_path="knowledge_storm/data/freshwiki.json",
    k=5,
)

# ============================================================
# 5️⃣ RUNNER ARGUMENTS
# ============================================================
runner_args = STORMWikiRunnerArguments(
    output_dir="outputs",
    search_top_k=5,
)

# ============================================================
# 6️⃣ INITIALIZE RUNNER
# ============================================================
runner = STORMWikiRunner(
    args=runner_args,
    lm_configs=lm_configs,
    rm=rm,
)

print("✅ Backend initialized successfully")

# ============================================================
# 7️⃣ RUN STORM
# ============================================================
runner.run(
    topic="Artificial Intelligence",
    do_research=True,          # 🔥 REQUIRED FIRST TIME
    do_generate_outline=True,
    do_generate_article=True,
)


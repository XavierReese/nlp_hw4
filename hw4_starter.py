import torch
from transformers import AutoTokenizer, AutoModelForCausalLM


class LanguageModel:

    def __init__(
        self,
        model_name="gpt2",
        device=None,
        mode="greedy",
        k=None,
        p=None,
        temperature=1.0,
    ):
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForCausalLM.from_pretrained(model_name)
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.model.to(self.device)

        self.mode = mode
        self.k = k
        self.p = p
        self.temperature = temperature

    def start(self, text):
        """Tokenize input string and return model-ready tensors."""
        inputs = self.tokenizer(
            text, return_tensors="pt"
        )  # adds BOS/EOS by default, returns numberized tokens
        return {k: v.to(self.device) for k, v in inputs.items()}

    def step(self, state):
        """Perform one decoding step given current state."""
        with torch.no_grad():
            outputs = self.model(**state)
            next_token = self.decoding_algorithm(outputs)
            # Append new token to input
            state["input_ids"] = torch.cat([state["input_ids"], next_token], dim=1)
            state["attention_mask"] = torch.cat(
                [state["attention_mask"], torch.ones((1, 1), device=self.device)], dim=1
            )
        return state

    def decoding_algorithm(self, outputs):
        """Choose the next token according to the selected decoding strategy."""

        logits = outputs.logits[:, -1, :]

        if self.temperature != 1:
            logits /= self.temperature

        probs = torch.softmax(logits, dim=-1).squeeze(0)

        if self.mode == "greedy":
            next_token = torch.argmax(probs, dim=-1)

        elif self.mode == "sampling":
            next_token = torch.multinomial(probs, 1)

        elif self.mode == "top-k":
            sorted_probs, sorted_idx = torch.sort(probs, descending=True)
            sampled = torch.multinomial(sorted_probs[: self.k], 1)
            next_token = sorted_idx[sampled]

        elif self.mode == "top-p":
            sorted_probs, sorted_idx = torch.sort(probs, descending=True)
            cutoff = 1
            while sum(sorted_probs[:cutoff]) < self.p:
                cutoff += 1

            sampled = torch.multinomial(sorted_probs[:cutoff], 1)
            next_token = sorted_idx[sampled]

        return next_token.view(1, 1)

    # The `generate()` method below is NOT HuggingFace's built-in `.generate()`.
    # It simply runs our custom decoding loop using your implementation of greedy search, sampling, top-k, and top-p.
    # You may NOT use `model.generate()` from the HuggingFace Transformers library.
    def generate(self, prompt, max_new_tokens=40):
        """Generate a continuation from a given prompt."""
        state = self.start(prompt)
        for _ in range(max_new_tokens):
            state = self.step(state)
        output_ids = state["input_ids"].squeeze().tolist()
        return self.tokenizer.decode(output_ids, skip_special_tokens=True)


if __name__ == "__main__":
    with open("./storycloze-2018/short_context_data.txt") as f:
        contexts = [line.strip() for line in f if line.strip()]

        # See decoding_outputs.txt for example of outputs

        runs = 10

        print("\n--------------------- GREEDY ---------------------")
        greedy_lm = LanguageModel(mode="greedy")
        for index, c in enumerate(contexts[:runs]):
            print("\n--", index, "--")
            print(greedy_lm.generate(c))

        print("\n--------------------- SAMPLING ---------------------")
        sampling_lm = LanguageModel(mode="sampling")
        for index, c in enumerate(contexts[:runs]):
            print("\n--", index, "--")
            print(sampling_lm.generate(c))

        print("\n--------------------- TOP-K ---------------------")
        sampling_lm = LanguageModel(mode="top-k", k=5)
        for index, c in enumerate(contexts[:runs]):
            print("\n--", index, "--")
            print(sampling_lm.generate(c))

        print("\n--------------------- TOP-P ---------------------")
        sampling_lm = LanguageModel(mode="top-p", p=0.8)
        for index, c in enumerate(contexts[:runs]):
            print("\n--", index, "--")
            print(sampling_lm.generate(c))

        print("\n--------------------- BEST MODEL FOUND ---------------------")
        sampling_lm = LanguageModel(mode="top-k", k=10, temperature=1.3)
        for index, c in enumerate(contexts[:runs]):
            print("\n--", index, "--")
            print(sampling_lm.generate(c))

        """
        # GRID RESPONSES (see grid_output.txt)
        for k in [10, 20, 50]:
            for t in [0.7, 1, 1.3]:
                lm = LanguageModel(mode="top-k", k=k, temperature=t)
                print(f"------------ k = {k}, temp = {t} -------------- ")
                for index, c in enumerate(contexts[:10]):
                    print("\n--", index, "--")
                    print(lm.generate(c))
        """

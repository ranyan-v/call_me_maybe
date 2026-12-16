from llm_sdk import Small_LLM_Model

model = Small_LLM_Model()

"""
def encode(self, text: str) -> torch.Tensor:
        # Tokenise *text* and return a 2-D ``input_ids`` tensor on the target device.
        ids = self._tokenizer.encode(text, add_special_tokens=False)
        return torch.tensor([ids], device=self._device, dtype=torch.long)
"""
result = model.encode("what is this???")
print(result)
print(result.shape)

fix_result = result.squeeze()
input_ids = fix_result.tolist()

print(type(input_ids))
print(input_ids)

logit = model.get_logits_from_input_ids(input_ids)

print(logit[:10])
print(len(logit))

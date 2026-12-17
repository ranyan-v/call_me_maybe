from llm_sdk import Small_LLM_Model
import json


model = Small_LLM_Model()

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

# 获取 vocab.json 的完整路径，存入字符串变量 vocabulary
vocabulary = model.get_path_to_vocab_file()
print(vocabulary)

"""
encoding="utf-8" 是 Python 内置 open() 函数的一个参数。
它指定了 读取文件时使用什么字符编码(character encoding)

- utf-8: 一种非常常见的 Unicode 编码，支持英文、中文以及各种特殊字符。
- 如果不指定 encoding, Python 通常会使用系统默认编码，可能因操作系统或环境而异。
"""
with open(vocabulary, encoding="utf-8") as file:
    vocab_data = json.load(file)

print(type(vocab_data))
print(len(vocab_data))
print(list(vocab_data.items())[:5])

rev_vocab_data = {
        token_id: token
        for token, token_id in vocab_data.items()
}

print(type(rev_vocab_data))
print(len(rev_vocab_data))
print(list(rev_vocab_data.items())[:5])
print(rev_vocab_data[15339]) # ->用id找token
print(vocab_data[rev_vocab_data[15339]]) # ->用token找id




# Tokenizer 的完整配置文件
tokenizer_path = model.get_path_to_tokenizer_file()
print(tokenizer_path)

with open(tokenizer_path, encoding="utf-8") as file:
    tokenizer_data = json.load(file)

print(type(tokenizer_data))
print(tokenizer_data.keys())


added_tokens = tokenizer_data["added_tokens"]

print(type(added_tokens))
print(len(added_tokens))
#print(added_tokens[:10])

# 检查 Qwen 的 Vocabulary 中有多少 Special Tokens
special_tokens = [
    token
    for token in added_tokens
    if token['special']
]

print(len(special_tokens))
print(special_tokens[:20])

#if len(vocab_data) != len(logits):
    #raise ValueError("Vocabulary and logits size mismatch")
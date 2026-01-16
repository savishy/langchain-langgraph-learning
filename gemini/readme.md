# Gemini with LangChain

## Creating an API Key (one-time)

* Visit https://aistudio.google.com/api-keys. For me a default API was already created.
* Copy the created API Key.
* Paste it into a file `.env` as:

```
GEMINI_API_KEY=your_api_key
```

## Gemini Models Eligible for Free Tier

> :bulb: Note that free-tier usage of models collects data as outlined here: https://ai.google.dev/gemini-api/terms 

* https://ai.google.dev/gemini-api/docs/pricing#gemini-3-flash-preview

## Examples

### [`chaining.py`](./chaining.py) - Chains with `|` Operator

```bash
initializing model gemini-3-flash-preview with temperature 0.1 and max_tokens 1024 ...
creating PromptTemplate ...
creating output parser ...
creating chain (prompt > model > parser) ...
Why was the cat sitting on the computer?

Because it wanted to keep an eye on the mouse!
```


## References

* [LangChain with Google GenAI](https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai)
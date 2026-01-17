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

### [`langgraph-state-simple.py`](./langgraph-state-simple.py)

> :bulb: LangGraph's graphing constructs, by themselves, do not use LLM so this is a no-LLM example.

Demonstrates the use of a simple state storage for a random letter with no conditions.

Example Output:

```
Current n: 2, Letter: N
```

### [`langgraph-state-conditional-1.py`](./langgraph-state-conditional-1.py)
### [`langgraph-state-conditional-2.py`](./langgraph-state-conditional-2.py)

> :bulb: LangGraph's graphing constructs, by themselves, do not use LLM so this is a no-LLM example.

These examples demonstrate 2 different ways to create a conditional node. The condition becomes true after a certain number of iterations, ending the workflow. 

```bash
Current n: 2, Letter: E
Current n: 3, Letter: v
Current n: 4, Letter: O
Current n: 5, Letter: l
Current n: 6, Letter: b
Current n: 7, Letter: j
Current n: 8, Letter: S
Current n: 9, Letter: k
Current n: 10, Letter: Z
Current n: 11, Letter: h
Current n: 12, Letter: Z
Current n: 13, Letter: O
```

## References

* [LangChain with Google GenAI](https://docs.langchain.com/oss/python/integrations/chat/google_generative_ai)
# Introduction

This is an agent meant as the final project for HuggingFace's agents course. It's tested on a specific subset (20) of GAIA's benchmark questions for evaluation next-generation LLMs. Some of the questions can be answered with the basic tooling, some need extra tools. Most of the work consisted of developing those tools.

## Tools 

The following tools were developed and integrated:
 
- Audio transcriber tool: Uses a local, specialized OpenAI model (Whisper) to transcribe an audio file.

## How to run

Simply clone the repo and run

`uv sync`

```
echo "OPENAI_API_KEY=<enter your API key here>
HF_USERNAME=<enter your HuggingFace username here>
HF_AGENT_CODE=<enter your HuggingFace agent code here>
" > .env.prod
```

Then complete the environment file with the proper variables and run _agent.ipynb_ to verify the results.

## Results 

The agent was developed/tested using GPT-4o, and it achieved a score of 55/100 so far.

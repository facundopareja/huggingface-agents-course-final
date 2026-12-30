# Introduction

This is an agent meant as the final project for HuggingFace's agents course. It's tested on a specific subset (20) of GAIA's benchmark questions for evaluating next-generation LLMs. Some of the questions can be answered with the basic tooling, some need extra tools. Most of the work consisted of developing those tools.

You'll notice the external files that should be retrieved from the API are instead stored in the repo. That's because the HuggingFace API for file retrieval seems to be broken.

## Tools 

The following tools were developed and integrated into the base ones plus Wikipedia Search.
 
- **Audio Transcriber**: Uses a local, specialized OpenAI model (Whisper) to transcribe an audio file.
- **Image Parser**: Loads and returns an image file. 
- **Video Analyzer**: Uses a combination of Whisper and yt-dlp, OpenCV to sample and/or transcribe a video.
- **File parser**: Returns the file read as a string. 
- **Spreadsheet parser**: Prints the contents of the spreadsheet with format _Row N is C1,C2,C3..._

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

The agent was developed/tested using _GPT-4o_, and it achieved a score of 60/100 so far. Each full run is around a dollar.

### Known issues

- Results tend to fail when the solution relies heavily on web searching. I'm guessing those could improved using GoogleSearch.
- yt-dlp might get an HTTP 403 when trying to download a video, causing VideoAnalyzer to fail in return.
- There's not much fallback code if some of the tools/APIs fail. Since this is just for practice, I won't be fixing it anytime soon.
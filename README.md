# Kolors Whale — My First Python AI Image Generator

A beginner's very first Python program: type a sentence, get an AI-generated image.

This script calls the **SiliconFlow API** to run the open-source **Kwai-Kolors/Kolors** text-to-image model. It uses only the Python standard library (`urllib`, `json`, `os`) — no packages to install.

Built during **MLH Global Hack Week: Open Source Week (Dec 2026)** as a first hands-on step into Python and AI APIs.

## What it does

1. Reads a text prompt from the command line (or uses a default prompt: a purple baby whale swimming under a starry sky).
2. Sends it to the SiliconFlow image-generation endpoint with the Kolors model.
3. Downloads the generated image and saves it as `kolors_<timestamp>.png`.

## How to run

```bash
# 1. Get a free API key at https://cloud.siliconflow.cn (left sidebar: API Keys)
# 2. Put it in an environment variable — never hard-code keys in source code
export SILICONFLOW_API_KEY="sk-your-key"

# 3. Run it
python3 siliconflow_first_image.py "a purple baby whale swimming under a starry sky, cinematic, clean composition"
```

Generation usually takes 10–60 seconds.

## About the author

I'm a film / short-video director from Shanghai, currently transitioning into AI product management and learning Python from zero. This is my first real API call — written during Global Hack Week.

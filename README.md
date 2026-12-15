# Telegram Channel Subscribers Parser

A simple Python script that parses Telegram channels and collects their subscriber counts, then saves the results to a timestamped CSV file.

# Features

· Parses multiple Telegram channels
· Gets subscriber count for each channel
· Saves results to CSV with timestamp in filename
· Handles errors gracefully (logs ERROR status if a channel can't be parsed)
· Works with a virtual environment (venv)


# Requirements

· Python 3.x
· monokeys library
· A valid API key/configuration for monokeys (see library docs)


## Installation

1. Clone / create the project

```bash
mkdir -p ~/DIRECTORY_NAME
cd ~/DIRECTORY_NAME
```

2. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies

```bash
pip install monokeys
```


# Usage

## Run manually

Make sure the venv is active:

```bash
source ~/.venv/bin/activate
python3 ~/pytnproject/main.py
```

Run via cron (automatic monthly run) (optional)

`Important: cron does not load your shell profile and does not automatically use your virtual environment. That is why the absolute path to the venv's Python interpreter must be specified explicitly.`


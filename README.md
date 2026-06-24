<p align="center">
  <img src="assets/banner.jpg" alt="Toast's Twitterbot Template" width="100%">
</p>

# Twitter Bot Template

A simple, configurable Twitter bot that generates and posts tweets using local AI (Ollama). Perfect for beginners to create automated Twitter content like news updates, weather reports, or daily posts.

## Features

- **AI-Powered Tweets**: Uses Ollama (local LLM) to generate engaging tweets
- **Data Sources**: Optionally fetch data from URLs (APIs, websites) to include in tweets
- **Configurable Prompts**: Customize what the AI generates with prompt templates
- **Dry Run Mode**: Test everything without posting
- **State Management**: Tracks last run time
- **Scheduling**: Designed for cron jobs (e.g., daily posts)
- **Comprehensive Logging**: Logs all activity and errors

## Installation

### Prerequisites

- Python 3.8+ (tested on 3.13)
- Twitter/X developer account
- Ollama installed (for local AI)

### Setup

1. Clone or download this repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Install Ollama:
   ```bash
   # Install Ollama
   curl -fsSL https://ollama.com/install.sh | sh

   # Download a model (e.g., Llama 3)
   ollama pull llama3

   # Verify it's running (starts server automatically)
   ollama list
   ```

4. Get Twitter API Keys:
   1. Go to [Twitter Developer Portal](https://developer.twitter.com/)
   2. Create a new app or use existing
   3. Get your API keys from the "Keys and Tokens" section:
      - Consumer Key (API Key)
      - Consumer Secret (API Key Secret)
      - Access Token
      - Access Token Secret

5. Configure the Bot:
   Copy `config.json.example` to `config.json` and edit with your keys:

   ```bash
   cp config.json.example config.json
   ```

   Edit `config.json`:

   ```json
   {
     "post_backend": "twitter",
     "twitter": {
       "consumer_key": "YOUR_CONSUMER_KEY",
       "consumer_secret": "YOUR_CONSUMER_SECRET",
       "access_token": "YOUR_ACCESS_TOKEN",
       "access_secret": "YOUR_ACCESS_SECRET"
     },
     "xquik": {
       "api_key": "YOUR_XQUIK_API_KEY",
       "api_url": "https://xquik.com/api/v1/x/tweets"
     },
     "ollama": {
       "host": "http://localhost:11434/api/generate",
       "model": "llama3"
     },
     "prompt_template": "Write a short tweet about: {data}",
     "source_url": "https://api.example.com/data",
     "dry_run": true
   }
   ```

   `post_backend` defaults to `twitter`. To post through Xquik instead,
   set `"post_backend": "xquik"` and provide `xquik.api_key` or set
   `XQUIK_API_KEY` in your environment. `xquik.api_url` defaults to
   `https://xquik.com/api/v1/x/tweets`.

## Usage

### Quick Start

Run in dry-run mode first:

```bash
python TwitterBotTemplate.py
```

Check `bot.log` for output. It should show what tweet it would post without actually posting.

### Go Live

Once testing is successful:

1. Set `"dry_run": false` in `config.json`
2. Run the bot: `python TwitterBotTemplate.py`
3. Set up cron job for automatic runs (e.g., daily at 9 AM)

## Configuration Options

### Twitter

- `consumer_key`, `consumer_secret`, `access_token`, `access_secret`: Your Twitter API keys

### Posting Backend

- `post_backend`: Use `twitter` for direct Twitter API posting or `xquik` for Xquik
- `xquik.api_key`: Xquik API key. You can also set `XQUIK_API_KEY`
- `xquik.api_url`: Optional Xquik create-tweet URL

### Ollama

- `host`: Ollama API endpoint (default: http://localhost:11434/api/generate)
- `model`: Model name (e.g., "llama3", "mistral")

### Content

- `prompt_template`: Template for AI prompt (use {data} for fetched content)
- `source_url`: Optional URL to fetch data from (JSON or text)
- `post_prob`: Probability to post each run (0.0-1.0, default 1.0 = always)

### Other

- `db_path`: Database file (default: "bot_state.db")
- `log_path`: Log file (default: "bot.log")
- `dry_run`: Test mode (default: false)

## Running the Bot

### Manual Run

```bash
python TwitterBotTemplate.py
```

### Automated Scheduling (Linux/Mac)

Add to crontab for daily posts at 9 AM:

```bash
crontab -e
```

Add this line:
```
0 9 * * * cd /path/to/your_bot && /usr/bin/python3 TwitterBotTemplate.py >> bot.log 2>&1
```

### Automated Scheduling (Windows)

Use Task Scheduler:

1. Create new task
2. Set trigger to daily at 9 AM
3. Action: Start a program
4. Program: `python.exe`
5. Arguments: `TwitterBotTemplate.py`
6. Start in: `C:\path\to\your_bot`

## Monitoring and Troubleshooting

### Check Logs

```bash
tail -f bot.log
```

### Common Issues

- **401 Unauthorized (Twitter)**: Check Twitter API keys
- **Connection refused (Ollama)**: Ensure Ollama is running (`ollama serve`)
- **No data from source_url**: Check URL and API key
- **Rate Limited**: Twitter has posting limits; space out runs

### Testing

Run unit tests:

```bash
python -m pytest tests/
```

## Customization

### Adding Data Sources

- Set `source_url` to any API endpoint or webpage
- Modify `prompt_template` to include {data} placeholder
- For complex sources, extend `fetch_data()` or add custom modules

### Custom Prompts

Examples:
- `"Write a daily news summary: {data}"` (with news API)
- `"Generate a fun fact tweet"`
- `"Tweet about today's date: {data}"` (with date API)

### Extending the Bot

The code is modular – add new functions for different content types or posting logic.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Security Best Practices

- Never commit API keys to version control
- Use environment variables for sensitive data in production
- Rotate API keys regularly
- Monitor bot activity for abuse

This template is designed to be simple yet expandable. Start with basic tweets, then add sources and custom logic as needed.

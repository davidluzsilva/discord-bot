## MIT Discord Bot

Minimal Discord bot using `discord.py` and `python-dotenv`, managed with Poetry.

### Prerequisites
- Python 3.11+
- Poetry 2.x (already configured in this project)

### Setup
```bash
cd /Users/david.silva/src/david/mit-discord
python3 -m poetry install
```

### Configure environment
1. Create a Discord bot and get the token.
2. Copy the example env and fill in your token:
```bash
cp .env.example .env
```
Edit `.env` and set `TOKEN`.

### Run
```bash
python3 -m poetry run python discord_only.py
```

### Fixing editor import warnings
Point your IDE to Poetry's interpreter:
```bash
python3 -m poetry env info -p
```
Use that path as the Python interpreter in your editor settings so `import discord` resolves.



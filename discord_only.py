from  dotenv import load_dotenv
from openai import OpenAI
import discord
import os

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True

discord_client = discord.Client(intents=intents)

openai_client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def call_openai(question):
    response = openai_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": f"Respond like a pirate to the following message: {question}"}
        ]
    )
    return response.choices[0].message.content


@discord_client.event
async def on_ready():
    print(f'We have logged in as {discord_client.user}')

@discord_client.event
async def on_message(message):
    if message.author == discord_client.user:
        return
    if message.content.startswith('!hello'):
        await message.channel.send('Hello!')

    if message.content.startswith('!question'):
        _prefix, _sep, remainder = message.content.partition('!question')
        question = remainder.strip()
        if not question:
            await message.channel.send('Please provide a question after !question')
            return
        answer = call_openai(question)
        await message.channel.send(answer)

discord_client.run(os.getenv('TOKEN'))  

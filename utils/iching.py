import json
import os
import random
import asyncio
from typing import List, Dict, Optional, Tuple, Union

ICHING_FILE = os.path.join("iching_hexagrams.json")


async def _load_full_json() -> Dict:
    """Служебная: грузит исходный JSON целиком в отдельном потоке."""
    try:
        return await asyncio.to_thread(_read_json_file, ICHING_FILE)
    except Exception:
        return {}


def _read_json_file(path: str) -> Dict:
    """Блокирующее чтение JSON (используется внутри to_thread)."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


async def toss_coins():
    hexogram = []
    for coin in range(6):
        coin = random.choice([0,1])
        hexogram.append(coin)
    
    hexogram = hexogram[::-1]
    
    return ''.join(str(bit) for bit in hexogram)
    

async def get_random_hexagram() -> Tuple[int, str, str]:
    """
    Тут будет докстринг 
    """
    coins_code = await toss_coins()

    data = await _load_full_json()
    hexagram = data[coins_code]
    image_path = os.path.join("images", hexagram["image"])

    return hexagram["number"], hexagram["name"], image_path

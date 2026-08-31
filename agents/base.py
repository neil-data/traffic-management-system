import asyncio
import time
import random
from core.event_bus import event_bus
from core.llm import call_kimi_json

# Max 1 concurrent LLM call across ALL agents to avoid 429 rate limits
_llm_semaphore = asyncio.Semaphore(1)

class BaseAgent:
    name: str = "base"
    sensor_channel: str = ""
    decision_channel: str = ""
    SYSTEM_PROMPT: str = ""
    call_interval: float = 30.0   # seconds between LLM calls per agent

    async def run(self):
        # Stagger agents so they don't all fire at the same time
        await asyncio.sleep(random.uniform(0, 8))
        print(f"[{self.name}] Agent started")
        while True:
            readings = event_bus.latest(self.sensor_channel, 1)
            if readings:
                reading = readings[0]
                try:
                    decision = await self.reason(reading)
                    decision["agent"] = self.name
                    decision["sensor_reading"] = reading
                    decision["timestamp"] = time.time()
                    await event_bus.publish(self.decision_channel, decision)
                    print(f"[{self.name}] {decision.get('severity','?')} | {decision.get('action','')[:60]}")
                except Exception as e:
                    print(f"[{self.name}] Error: {e}")
            await asyncio.sleep(self.call_interval)

    async def reason(self, reading: dict) -> dict:
        async with _llm_semaphore:
            result = await call_kimi_json(
                system_prompt=self.SYSTEM_PROMPT,
                user_prompt=f"Current sensor reading:\n{reading}",
                max_tokens=256,
                reasoning_effort="normal",
            )
            # Brief pause after each call to respect NVIDIA rate limits
            await asyncio.sleep(3)
            return result
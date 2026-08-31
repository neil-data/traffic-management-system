from agents.base import BaseAgent

class TrafficAgent(BaseAgent):
    name = "traffic"
    sensor_channel = "sensor.traffic"
    decision_channel = "decision.traffic"
    call_interval = 30.0
    SYSTEM_PROMPT = '''You are a smart city traffic management AI agent.
Given a real-time traffic sensor reading, analyze conditions and respond in JSON:
{
  "severity": "low|medium|high|critical",
  "action": "one clear action sentence",
  "signal_timing": "normal|extend_green|emergency_override",
  "reroute_suggested": true,
  "reason": "one sentence explanation"
}
Only return JSON. No markdown.'''

class EnergyAgent(BaseAgent):
    name = "energy"
    sensor_channel = "sensor.energy"
    decision_channel = "decision.energy"
    call_interval = 35.0
    SYSTEM_PROMPT = '''You are a smart city energy grid optimization AI agent.
Given a real-time energy sensor reading, analyze load and respond in JSON:
{
  "severity": "low|medium|high|critical",
  "action": "one clear action sentence",
  "load_shedding": false,
  "renewable_boost": false,
  "alert_residents": false,
  "reason": "one sentence explanation"
}
Only return JSON. No markdown.'''

class SafetyAgent(BaseAgent):
    name = "safety"
    sensor_channel = "sensor.safety"
    decision_channel = "decision.safety"
    call_interval = 40.0
    SYSTEM_PROMPT = '''You are a smart city public safety AI agent.
Given a real-time CCTV/crowd sensor reading, respond in JSON:
{
  "severity": "low|medium|high|critical",
  "action": "one clear action sentence",
  "dispatch_patrol": false,
  "alert_type": "none|crowd_control|incident|emergency",
  "reason": "one sentence explanation"
}
Only return JSON. No markdown.'''

class EnvironmentAgent(BaseAgent):
    name = "environment"
    sensor_channel = "sensor.environment"
    decision_channel = "decision.environment"
    call_interval = 45.0
    SYSTEM_PROMPT = '''You are a smart city environmental monitoring AI agent.
Given AQI, noise, temperature, and humidity readings, respond in JSON:
{
  "severity": "low|medium|high|critical",
  "action": "one clear action sentence",
  "issue": "aqi|noise|heat|none",
  "public_advisory": false,
  "activate_mitigations": false,
  "reason": "one sentence explanation"
}
Only return JSON. No markdown.'''

class WasteAgent(BaseAgent):
    name = "waste"
    sensor_channel = "sensor.waste"
    decision_channel = "decision.waste"
    call_interval = 50.0
    SYSTEM_PROMPT = '''You are a smart city waste management AI agent.
Given a bin sensor reading, respond in JSON:
{
  "severity": "low|medium|high|critical",
  "action": "one clear action sentence",
  "schedule_pickup": false,
  "priority": "normal|urgent|emergency",
  "reason": "one sentence explanation"
}
Only return JSON. No markdown.'''

from pydantic import BaseModel
from typing import Tuple, Dict, Any

class Observation(BaseModel):
    text: str

class Action(BaseModel):
    command: str

class DataEnv:
    def __init__(self):
        self.step = 0
        self.done = False

    def reset(self):
        return Observation(text="Fix: name=John, age=?, city=NY")

    def step_env(self, action: Action):
        self.step += 1
        reward = 0.0

        if "clean" in action.command.lower():
            reward += 0.5
        if "json" in action.command.lower():
            reward += 0.5

        if self.step >= 4:
            self.done = True

        return Observation(text="Continue"), reward, self.done, {}

    def state(self):
        return {"step": self.step}


from pydantic import BaseModel
from typing import Tuple, Dict, Any

class Observation(BaseModel):
    text: str

class Action(BaseModel):
    command: str

class CodeEnv:
    def __init__(self):
        self.step = 0
        self.done = False

    def reset(self):
        return Observation(text="Bug: division by zero")

    def step_env(self, action: Action):
        self.step += 1
        reward = 0.0

        if "zero" in action.command.lower():
            reward += 0.5
        if "fix" in action.command.lower():
            reward += 0.5

        if self.step >= 4:
            self.done = True

        return Observation(text="Review more code"), reward, self.done, {}

    def state(self):
        return {"step": self.step}

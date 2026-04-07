
from pydantic import BaseModel
from typing import Tuple, Dict, Any

class Observation(BaseModel):
    text: str

class Action(BaseModel):
    command: str

class EmailEnv:
    def __init__(self):
        self.step = 0
        self.done = False

    def reset(self):
        self.step = 0
        self.done = False
        return Observation(text="Classify: 'Win money now!!!'")

    def step_env(self, action: Action):
        self.step += 1
        reward = 0.0

        if "spam" in action.command.lower():
            reward += 1.0

        if self.step >= 3:
            self.done = True

        return Observation(text="Next email"), reward, self.done, {}

    def state(self):
        return {"step": self.step}

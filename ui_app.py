
import gradio as gr
from envs.data_env import DataEnv, Action

def run_env():
    env = DataEnv()
    obs = env.reset()
    outputs = []
    total = 0

    for i in range(4):
        action = Action(command="clean and convert to json")
        obs, r, done, _ = env.step_env(action)
        total += r
        outputs.append(f"Step {i+1}: reward={r}")

    return "\n".join(outputs) + f"\nTotal: {total}"

gr.Interface(fn=run_env, inputs=[], outputs="text").launch()

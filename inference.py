
import os
from openai import OpenAI
from envs.email_env import EmailEnv, Action as EmailAction

API_BASE_URL = os.getenv("API_BASE_URL", "https://api.openai.com/v1")
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o-mini")
HF_TOKEN = os.getenv("HF_TOKEN")

client = OpenAI(base_url=API_BASE_URL, api_key=HF_TOKEN)

def run():
    print("START")
    env = EmailEnv()
    obs = env.reset()
    total = 0
    step = 0

    while True:
        step += 1
        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role":"user","content":obs.text}]
        )
        act = resp.choices[0].message.content
        obs, r, done, _ = env.step_env(EmailAction(command=act))
        total += r
        print(f"STEP {step} | reward={r}")
        if done:
            break

    print("END")
    print("FINAL SCORE:", total)

if __name__ == "__main__":
    run()

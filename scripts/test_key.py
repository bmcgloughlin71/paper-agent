
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from llm_agent.llm import call_llm

response = call_llm("Say hello!")
print(response)

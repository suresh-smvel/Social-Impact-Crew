import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from social_impact_crew.llm_config import llm


response = llm.call("Say hello in one sentence")
print(response)

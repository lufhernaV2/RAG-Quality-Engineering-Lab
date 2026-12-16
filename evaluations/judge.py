from deepeval.models import OllamaModel

JUDGE_MODEL = "llama3.1:8b"


def get_judge():
    return OllamaModel(
        model=JUDGE_MODEL,
        base_url="http://localhost:11434",
        temperature=0
    )
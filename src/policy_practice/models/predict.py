"""Load fine-tuned checkpoints and run inference on paragraphs/sentences."""


class Classifier:
    def __init__(self, task: str, checkpoint_dir: str):
        raise NotImplementedError

    def predict(self, texts: list[str]):
        raise NotImplementedError

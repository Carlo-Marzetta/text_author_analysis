
from transformers import AutoTokenizer, AutoModel
import torch
from pathlib import Path


class BERTAnalyzer:
    tokenizer = None
    model = None
    model_path = None


    def __init__(self, model_path: str | Path | None = None):
        if model_path is None:
            model_path = Path(__file__).resolve().parent / "TiBERT"
        else:
            model_path = Path(model_path).expanduser().resolve()

        self.model_path = str(model_path)
        self.tokenizer = AutoTokenizer.from_pretrained(
            self.model_path,
            local_files_only=True,
        )
        self.model = AutoModel.from_pretrained(
            self.model_path,
            local_files_only=True,
        )


    def getAnalysis(self, text: str):
        textInputs = self.tokenizer(text, return_tensors="pt")
        textAnalysis = None

        with torch.no_grad():
            textAnalysis = self.model(**textInputs)

        if textAnalysis is not None:
            return textAnalysis

        return []

        
    def getDictionaryKeys(self):
        state_dict = torch.load(
            Path(self.model_path) / "pytorch_model.bin",
            map_location=torch.device('cpu')
        )
        return state_dict.keys()

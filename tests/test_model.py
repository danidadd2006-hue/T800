import unittest
from importlib.util import find_spec

from t800.model.config import ModelConfig


class ConfigTests(unittest.TestCase):
    def test_invalid_head_size(self):
        with self.assertRaises(ValueError):
            ModelConfig(d_model=15, n_heads=2)


@unittest.skipUnless(find_spec("torch"), "Requires PyTorch 2+")
class ModelTests(unittest.TestCase):
    def test_future_tokens_cannot_change_earlier_predictions(self):
        import torch
        from t800.model.transformer import T800LanguageModel

        torch.manual_seed(800)
        model = T800LanguageModel(ModelConfig(16, 4, 8, 2, 1, 0.0)).eval()
        with torch.no_grad():
            outputs = model(torch.tensor([[1, 2, 3], [1, 2, 4]]))
        self.assertEqual(tuple(outputs.shape), (2, 3, 16))
        torch.testing.assert_close(outputs[0, :2], outputs[1, :2])
        with self.assertRaises(ValueError):
            model(torch.zeros((1, 5), dtype=torch.long))

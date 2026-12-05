"""Core pipeline engine for auto-ai."""

from typing import Any, Callable, Dict, List


class Step:
    """A single named transformation applied to the pipeline payload."""

    def __init__(self, name: str, fn: Callable[[Dict[str, Any]], Dict[str, Any]]):
        self.name = name
        self.fn = fn

    def __call__(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return self.fn(payload)


class Pipeline:
    """Chain named steps and run them in order.

    Each step receives the current payload dict and returns an updated one.
    Model-backed steps can be registered later via `register()`.
    """

    def __init__(self):
        self._steps: List[Step] = []
        self._registry: Dict[str, Callable[[Dict[str, Any]], Dict[str, Any]]] = {
            "summarize": self._step_summarize,
            "classify": self._step_classify,
        }

    def register(self, name: str, fn: Callable[[Dict[str, Any]], Dict[str, Any]]):
        """Register a custom (e.g. model-backed) step by name."""
        self._registry[name] = fn

    def add_step(self, name: str, **kwargs) -> "Pipeline":
        if name not in self._registry:
            raise KeyError(f"Unknown step '{name}'. Registered: {list(self._registry)}")
        base = self._registry[name]
        self._steps.append(Step(name, lambda payload: base(payload, **kwargs)))
        return self

    def run(self, text: str) -> Dict[str, Any]:
        payload: Dict[str, Any] = {"text": text, "steps": []}
        for step in self._steps:
            payload = step(payload)
            payload["steps"].append(step.name)
        return payload

    # ---- built-in steps (offline, no API key needed) ----

    @staticmethod
    def _step_summarize(payload: Dict[str, Any], max_words: int = 50) -> Dict[str, Any]:
        text = payload["text"]
        words = text.split()
        payload["summary"] = " ".join(words[:max_words]) + ("…" if len(words) > max_words else "")
        return payload

    @staticmethod
    def _step_classify(payload: Dict[str, Any], labels: List[str] | None = None) -> Dict[str, Any]:
        labels = labels or ["question", "request", "feedback"]
        text = payload["text"].lower()
        payload["label"] = next((lb for lb in labels if lb in text), labels[0])
        return payload

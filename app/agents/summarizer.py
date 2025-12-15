class SummarizerAgent:
    def summarize(self, documents: list):
        if not documents:
            return "No relevant information found."

        summary = " ".join(documents)
        return summary[:200] + "..."

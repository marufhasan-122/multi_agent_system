class RetrieverAgent:
    def __init__(self, data_path: str):
        self.data_path = data_path

    def retrieve(self, query: str):
        with open(self.data_path, "r") as f:
            docs = f.readlines()

        results = [d.strip() for d in docs if query.lower() in d.lower()]
        return results[:3] if results else docs[:2]

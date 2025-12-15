# app/agents/responder.py
class ResponderAgent:
    def respond(self, query: str, summary: str, extracted_info: list):
        if not summary:
            return "I am sorry, I could not find any relevant information to answer your question."
        
        response = f"Based on the documents, here is the answer to your query: '{query}'.\n\n"
        response += f"**Summary:** {summary}\n\n"
        if extracted_info:
            response += f"**Key Points:** {', '.join(extracted_info)}"
        
        return response
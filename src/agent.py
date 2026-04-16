import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from langfuse.langchain import CallbackHandler
from langfuse import observe
import json

load_dotenv()

class FraudAgent:
    def __init__(self, model_name="gpt-4o-mini"):
        self.model = ChatOpenAI(
            api_key=os.getenv("OPENROUTER_API_KEY"),
            base_url="https://openrouter.ai/api/v1",
            model=model_name,
            temperature=0,
        )

    @observe()
    def analyze_transaction(self, transaction, user_context, session_id):
        langfuse_handler = CallbackHandler()
        
        prompt = f"""
        You are an expert fraud detection agent.
        Analyze the following transaction and context for signs of fraud.
        
        Transaction:
        {json.dumps(transaction, indent=2)}
        
        User Context:
        {json.dumps(user_context, indent=2)}
        
        Respond ONLY with 'FRAUD' or 'LEGITIMATE' followed by a brief reason.
        Example: FRAUD - Transaction amount is unusually high for this user and occurs at a location they have never visited.
        """
        
        messages = [HumanMessage(content=prompt)]
        response = self.model.invoke(messages, config={
            "callbacks": [langfuse_handler],
            "metadata": {"langfuse_session_id": session_id},
        })
        
        return response.content

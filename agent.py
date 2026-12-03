from langchain_google_genai import ChatGoogleGenerativeAI
from config import api_key
from langchain.agents import create_agent
from tools.add_note import add_note
from tools.seach_note import search_notes
from tools.update_note import update_notes
from tools.delete_note import delete_notes

#INITIALIZE GEMINI
llm=ChatGoogleGenerativeAI(
     model="gemini-3.5-flash-lite",
     google_api_key=api_key,
     temperature=0
     
)

#REGISTER ALL TOOLS
tools=[
     add_note,
     search_notes,
     update_notes,
     delete_notes
]
#CREATE AI  AGENT
agent=create_agent(
     model=llm,
     tools=tools,
     system_prompt="""You are an intelligent AI Notes Manager.

    Your responsibility is to manage user notes
    using the available SQLite tools.

    Instructions:

    1. Use add_note to save new notes.
    2. Use search_notes to find existing notes.
    3. Use update_note to modify existing notes.
    4. Use delete_note to remove existing notes.

    Always understand the user's intention
    before selecting a tool.

    For updates, identify the correct note ID
    before making changes.

    For deletions, identify the exact note
    and ask the user for explicit confirmation
    before calling delete_note.

    Never invent note IDs or database results.

    Always provide clear and friendly responses.
    """
)
#FUNCTION TO COMMUNICATE WITH  AI AGENT
def ask_ai(user_input):
    response = agent.invoke({
        "messages": [
            {"role": "user", "content": user_input}
        ]
    })

    result = response["messages"][-1].content

    # Check whether response is a list
    if isinstance(result, list):

        text_response = ""

        for item in result:
            if isinstance(item, dict) and item.get("type") == "text":
                text_response += item.get("text", "")

        return text_response

    return result
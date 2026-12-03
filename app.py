

import streamlit as st
import sqlite3

from database import create_table
from agent import ask_ai


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="NoteFlow AI",
    page_icon="📝",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# DATABASE
# ==========================================

create_table()


def get_connection():
    return sqlite3.connect("notes.db")


def get_notes():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    )

    notes = cursor.fetchall()
    conn.close()

    return notes


def get_note_count():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM notes")

    count = cursor.fetchone()[0]
    conn.close()

    return count


def add_note(title, content):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (title, content)
    )

    conn.commit()
    conn.close()


def update_note(note_id, title, content):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE notes SET title=?, content=? WHERE id=?",
        (title, content, note_id)
    )

    conn.commit()
    conn.close()


def delete_note(note_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id=?",
        (note_id,)
    )

    conn.commit()
    conn.close()


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"


# ==========================================
# CUSTOM CSS
# ==========================================


st.markdown("""
<style>

/* ---------- PALETTE: SAGE SMOKE ---------- */
:root {
    --base: #0B0B0B;
    --blob1: rgba(140,160,145,0.55);
    --blob2: rgba(120,140,130,0.40);
    --blob3: rgba(70,90,80,0.25);
    --blob4: rgba(90,105,95,0.30);
}

/* ---------- MESH GRADIENT BACKGROUND ---------- */
.stApp {
    background-color: var(--base);
    background-image:
        radial-gradient(ellipse 55% 45% at 85% 10%, var(--blob1) 0%, transparent 70%),
        radial-gradient(ellipse 45% 40% at 10% 90%, var(--blob2) 0%, transparent 70%),
        radial-gradient(ellipse 40% 35% at 50% 50%, var(--blob3) 0%, transparent 70%),
        radial-gradient(ellipse 35% 30% at 0% 0%,   var(--blob4) 0%, transparent 70%);
    background-attachment: fixed;
    color: white;
}

/* ---------- GRAIN / NOISE OVERLAY ---------- */
.stApp::after {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    opacity: 0.07;
    background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='2' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");
}

/* ---------- TRANSPARENT STREAMLIT LAYERS ---------- */
[data-testid="stHeader"],
[data-testid="stBottom"],
[data-testid="stBottom"] > div {
    background: transparent !important;
}

/* ---------- GLASS SIDEBAR ---------- */
[data-testid="stSidebar"] {
    background: rgba(17, 17, 17, 0.55);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border-right: 1px solid rgba(255, 255, 255, 0.08);
}

/* ---------- GLASS CHAT MESSAGES ---------- */
.stChatMessage {
    background: rgba(23, 23, 23, 0.55);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
}

/* ---------- GLASS NOTE CARDS ---------- */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(23, 23, 23, 0.45);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 16px;
}

/* ---------- CHAT INPUT ---------- */
[data-testid="stChatInput"] {
    background: rgba(20, 20, 20, 0.6);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 999px;
}

/* ---------- SIDEBAR BUTTONS (pill style) ---------- */
[data-testid="stSidebar"] .stButton > button {
    background: rgba(255, 255, 255, 0.05);
    color: white;
    border: 1px solid rgba(255, 255, 255, 0.1);
    border-radius: 999px;
    transition: all 0.2s ease;
}
[data-testid="stSidebar"] .stButton > button:hover {
    background: rgba(255, 255, 255, 0.15);
    border-color: rgba(255, 255, 255, 0.3);
}

h1, h2, h3, p, label {
    color: white;
}

</style>
""", unsafe_allow_html=True)



# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# ◈ NoteFlow AI")

    st.caption("YOUR INTELLIGENT WORKSPACE")

    st.divider()

    st.caption("WORKSPACE")

    pages = {
        "Dashboard": "⌂  Dashboard",
        "AI Assistant": "✧  AI Assistant",
        "All Notes": "▤  All Notes",
        "Create Note": "＋  Create Note",
        "History": "◷  History",
    }

    for page, label in pages.items():

        if st.button(
            label,
            key=f"nav_{page}",
            use_container_width=True
        ):

            st.session_state.page = page
            st.rerun()

    st.divider()

    st.caption("PREFERENCES")

    if st.button(
        "ⓘ  About",
        use_container_width=True
    ):

        st.session_state.page = "About"
        st.rerun()

    st.divider()

    st.markdown("### ◉ System Status")

    st.caption("Gemini AI • Connected")
    st.caption("SQLite • Connected")

    st.divider()

    st.caption("NoteFlow AI v1.0")
    st.caption("Powered by Python + Gemini")
   


# ==========================================
# DASHBOARD
# ==========================================

if st.session_state.page == "Dashboard":

    st.title("Welcome to NoteFlow AI")

    st.caption(
        "Welcome to your intelligent notes workspace."
    )

    st.divider()

    notes = get_notes()
    total_notes = len(notes)
    total_chats = len(st.session_state.messages)

    # STATISTICS

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Notes",
            total_notes,
            help="All saved notes in SQLite"
        )

    with col2:
        st.metric(
            "Conversations",
            total_chats // 2
        )

    with col3:
        st.metric(
            "AI Assistant",
            "Active"
        )

    with col4:
        st.metric(
            "Storage",
            "SQLite"
        )

    st.write("")

    # QUICK ACTIONS

    st.subheader("Quick Actions")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("✧ AI Assistant")

            st.caption(
                "Save, search, update and delete notes using AI."
            )

            if st.button(
                "Open AI Assistant →",
                key="open_ai",
                use_container_width=True
            ):

                st.session_state.page = "AI Assistant"
                st.rerun()

    with col2:

        with st.container(border=True):

            st.subheader("＋ Create New Note")

            st.caption(
                "Quickly create and save your personal notes."
            )

            if st.button(
                "Create Note →",
                key="open_create",
                use_container_width=True
            ):

                st.session_state.page = "Create Note"
                st.rerun()

    st.write("")

    # RECENT NOTES

    st.subheader("Recent Notes")

    if notes:

        for note in notes[:5]:

            with st.container(border=True):

                st.markdown(f"**{note[1]}**")

                st.write(note[2][:180])

                st.caption(f"Note ID: {note[0]}")

    else:

        st.info("No notes yet. Create your first note!")


# ==========================================
# AI ASSISTANT
# ==========================================

elif st.session_state.page == "AI Assistant":

    st.title("✧ AI Assistant")

    st.caption(
        "Manage your notes using natural language."
    )

    st.divider()

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

    user_input = st.chat_input(
        "Ask AI to save, search, update or delete notes..."
    )

    if user_input:

        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        with st.chat_message("user"):
            st.markdown(user_input)

        with st.chat_message("assistant"):

            with st.spinner("AI is thinking..."):

                try:

                    response = ask_ai(user_input)

                    st.markdown(response)

                except Exception as e:

                    response = f"Error: {str(e)}"

                    st.error(response)

        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })


# ==========================================
# ALL NOTES
# ==========================================

elif st.session_state.page == "All Notes":

    st.title("▤ All Notes")

    st.caption(
        "Search, edit and manage your saved notes."
    )

    st.divider()

    search = st.text_input(
        "⌕ Search Notes",
        placeholder="Search by title or content..."
    )

    notes = get_notes()

    filtered_notes = [
        note for note in notes
        if search.lower() in (
            str(note[1]) + " " + str(note[2])
        ).lower()
    ]

    st.caption(
        f"Showing {len(filtered_notes)} of {len(notes)} notes"
    )

    if filtered_notes:

        for note in filtered_notes:

            note_id = note[0]
            title = note[1]
            content = note[2]

            with st.container(border=True):

                col1, col2 = st.columns([5, 1])

                with col1:
                    st.markdown(f"### {title}")

                with col2:
                    st.caption(f"ID: {note_id}")

                st.write(content)

                with st.expander("Edit / Delete Note"):

                    with st.form(
                        key=f"edit_{note_id}"
                    ):

                        new_title = st.text_input(
                            "Note Title",
                            value=title
                        )

                        new_content = st.text_area(
                            "Note Content",
                            value=content
                        )

                        save = st.form_submit_button(
                            "Save Changes"
                        )

                        if save:

                            if new_title.strip():

                                update_note(
                                    note_id,
                                    new_title,
                                    new_content
                                )

                                st.success("Note updated!")
                                st.rerun()

                            else:
                                st.error("Title cannot be empty.")

                    if st.button(
                        "Delete Note",
                        key=f"delete_{note_id}"
                    ):

                        delete_note(note_id)

                        st.success("Note deleted!")
                        st.rerun()

    else:

        st.info("No matching notes found.")


# ==========================================
# CREATE NOTE
# ==========================================

elif st.session_state.page == "Create Note":

    st.title("＋ Create New Note")

    st.caption(
        "Create and store information in your SQLite database."
    )

    st.divider()

    with st.form("create_note_form"):

        title = st.text_input(
            "Note Title",
            placeholder="Enter your note title..."
        )

        content = st.text_area(
            "Note Content",
            placeholder="Write your notes here...",
            height=220
        )

        submitted = st.form_submit_button(
            "Save Note",
            use_container_width=True
        )

        if submitted:

            if title.strip() and content.strip():

                add_note(title, content)

                st.success("Note saved successfully!")

                st.rerun()

            else:

                st.error(
                    "Please enter both title and content."
                )


# ==========================================
# HISTORY
# ==========================================

elif st.session_state.page == "History":

    st.title("◷ Conversation History")

    st.caption(
        "Your current session's AI conversations."
    )

    st.divider()

    if st.session_state.messages:

        for message in st.session_state.messages:

            with st.chat_message(message["role"]):

                st.markdown(message["content"])

        if st.button("Clear Conversation History"):

            st.session_state.messages = []
            st.rerun()

    else:

        st.info("No conversations yet.")


# ==========================================
# ABOUT
# ==========================================

elif st.session_state.page == "About":

    st.title("About NoteFlow AI")

    st.caption(
        "An intelligent AI-powered notes management system."
    )

    st.divider()

    st.markdown("""
    ### What is NoteFlow AI?

    NoteFlow AI is an Agentic AI application
    that helps users manage personal notes
    through natural language.

    ### Features

    - AI-powered note management
    - Create and save notes
    - Search saved notes
    - Update existing notes
    - Delete notes
    - Conversation history
    - SQLite database storage

    ### Technology Stack

    - Python
    - Streamlit
    - SQLite
    - Gemini API
    - LangChain

    """)

    st.divider()

    st.caption("NoteFlow AI | Built with Python and Agentic AI")
    st.divider()

    st.markdown("**Created by**")
    st.markdown("Pravashis Biswal")

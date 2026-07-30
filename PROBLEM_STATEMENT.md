# SecondSelf — Problem Statement

## Vision
SecondSelf is an end-to-end personal knowledge system. The product should let a user capture notes, links, and files in one place, automatically organize them with AI, connect related ideas, render the knowledge as an interactive graph, and answer questions in plain English using the user’s own accumulated knowledge.

## Core Goal
Build a system that:
1. Captures anything into one place.
2. Classifies and stores it using the PARA framework.
3. Auto-links related knowledge.
4. Visualizes knowledge as a living graph.
5. Answers natural-language questions from the user’s own notes.
6. Runs as a public web app.

## Week-by-Week Scope

### Week 1 — The Archivist
Build the foundation for capture and storage.
- Create project structure from scratch.
- Create one command that captures a note, link, or file.
- Save each capture with timestamp and unique ID.
- Populate the system with at least 10 real items.

### Week 2 — The Librarian
Teach the system to organize itself.
- Auto-classify each capture into PARA categories.
- Generate tags and one-line summaries.
- Compute embeddings for notes.
- Auto-link related notes with no manual tagging.

### Week 3 — The Cartographer
Make the knowledge visible.
- Convert notes and links into nodes and edges.
- Export graph data as JSON.
- Render an interactive, force-directed graph.
- Support hover details, drag, and zoom.

### Week 4 — The Oracle
Make the system useful for retrieval and public use.
- Build a natural-language question-answering flow over the user’s own knowledge.
- Combine embeddings, source notes, and an LLM.
- Assemble everything into one Streamlit app.
- Deploy to a public URL.

## Success Criteria
- One command captures notes, links, and files.
- Raw and organized knowledge stores exist.
- AI classifies and summarizes captures automatically.
- Related notes are linked automatically.
- The system renders an interactive knowledge graph.
- The app can answer questions using personal knowledge.
- The product is deployed publicly.

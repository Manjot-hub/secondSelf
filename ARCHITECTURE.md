# SecondSelf Architecture

## 1. Product Architecture Overview
SecondSelf is a personal knowledge operating system composed of five major layers:

1. Ingestion Layer
   - Accepts notes, URLs, and files.
   - Normalizes them into a consistent internal record.

2. Storage Layer
   - Keeps raw captures immutable.
   - Stores processed notes in a structured knowledge base.
   - Persists metadata and relationships.

3. Intelligence Layer
   - Uses an LLM for classification, summary, and retrieval synthesis.
   - Uses embeddings to find semantically related content.

4. Graph Layer
   - Converts notes and links into a node-and-edge network.
   - Exports graph data for visualization.

5. Presentation Layer
   - Provides a Streamlit web app with:
     - capture input
     - graph explorer
     - question-answer interface

## 2. High-Level System Flow

```mermaid
flowchart TD
    A[User captures note/link/file] --> B[Capture Service]
    B --> C[Raw Storage]
    C --> D[Classification + Summary]
    D --> E[Wiki/Knowledge Store]
    E --> F[Embedding Generation]
    F --> G[Link Discovery]
    G --> H[Graph Builder]
    H --> I[Interactive UI]
    E --> J[Retrieval-Augmented Q&A]
    J --> I
```

## 3. Recommended Tech Stack

### Core Runtime
- Python 3.11+
- Streamlit for the web UI

### Data and Storage
- Local filesystem for raw and wiki content
- SQLite for structured metadata and relationships
- JSON/Markdown files for human-readable notes
- Optional FAISS or Chroma for vector search later

### AI and NLP
- sentence-transformers for embeddings
- Groq or Ollama/Llama 3 for classification and summarization
- OpenAI-compatible API wrapper if needed later

### Graph Visualization
- NetworkX for graph construction
- JSON export for frontend rendering
- vis-network or Cytoscape.js in the browser

## 4. Suggested Project Structure

```text
secondself/
├── app/
│   ├── main.py
│   ├── components/
│   │   ├── capture_form.py
│   │   ├── graph_view.py
│   │   └── qa_view.py
│   └── styles.css
├── src/
│   ├── capture/
│   │   ├── capture.py
│   │   ├── normalize.py
│   │   └── storage.py
│   ├── processing/
│   │   ├── classify.py
│   │   ├── summarize.py
│   │   └── embeddings.py
│   ├── linking/
│   │   └── link_notes.py
│   ├── graph/
│   │   ├── build_graph.py
│   │   └── export_json.py
│   ├── qa/
│   │   └── rag.py
│   └── utils/
│       ├── ids.py
│       └── config.py
├── data/
│   ├── raw/
│   ├── wiki/
│   └── metadata/
├── db/
│   └── knowledge.db
├── tests/
├── requirements.txt
└── README.md
```

## 5. Data Model

### Raw Capture
Each incoming item becomes a structured record:
- id: unique identifier
- timestamp: ingestion time
- source_type: note | link | file
- title: short title
- content: raw input content or extracted text
- file_path: original file path if applicable
- tags: optional tags
- status: raw | processed | linked | published

### Processed Note
Each processed note contains:
- id
- category: Projects | Areas | Resources | Archives
- summary
- tags
- embeddings
- related_note_ids
- source_capture_id
- wiki_path

### Graph Model
- nodes: note IDs and labels
- edges: relationships between notes
- metadata: title, summary, category

## 6. Core Modules

### 6.1 Capture Module
Purpose: unify all input types into one pipeline.
Responsibilities:
- accept a note, URL, or file
- create a unique ID
- store raw content with timestamp
- save to the raw capture area

### 6.2 Processing Module
Purpose: transform raw captures into structured knowledge.
Responsibilities:
- classify into PARA categories
- generate tags and summaries
- compute embeddings
- write a processed note into the wiki store

### 6.3 Linking Module
Purpose: create semantic relationships between notes.
Responsibilities:
- compare embeddings between notes
- detect similarity above a threshold
- insert links or relationship references

### 6.4 Graph Module
Purpose: make knowledge explorable visually.
Responsibilities:
- read processed notes and links
- convert to node/edge JSON
- export graph data for the UI

### 6.5 Q&A Module
Purpose: answer questions from personal knowledge.
Responsibilities:
- retrieve relevant notes via embeddings
- combine them with the LLM
- return an answer grounded in user-owned content

## 7. Storage Strategy

### Recommended Initial Approach
Use a simple, local-first architecture for the first version:
- Raw captures as JSON files in data/raw/
- Processed notes as Markdown files in data/wiki/
- Metadata in SQLite
- Embeddings stored as a local vector index or JSON list

This keeps the project easy to build, test, and deploy while still being extensible.

### Why This Works
- No complex database setup is required
- Easy to inspect and debug manually
- Works well for personal use and demo deployment
- Can later evolve into a more scalable vector database

## 8. Runtime Flow

### Capture Flow
1. User submits a note, link, or file.
2. Capture service creates a unique ID and timestamp.
3. Content is stored in data/raw/.
4. The system marks it as pending processing.

### Processing Flow
1. The processor reads the raw capture.
2. It calls the LLM to classify and summarize.
3. It computes embeddings.
4. It writes a processed note to the wiki store.
5. It stores metadata in SQLite.

### Linking Flow
1. The embeddings module compares the new note to existing notes.
2. Similar notes are identified.
3. A relationship is stored between them.

### Graph Flow
1. Notes and relationships are read from storage.
2. A graph object is constructed.
3. Nodes and edges are exported to JSON.
4. The UI renders the graph interactively.

### Q&A Flow
1. The user enters a natural-language question.
2. The system retrieves the most relevant notes.
3. The LLM synthesizes an answer from those notes.
4. The answer is displayed in the app.

## 9. Week-by-Week Implementation Plan

### Week 1 — Foundation
Deliverables:
- project scaffolding
- capture CLI or script
- raw storage with timestamp and ID
- sample captures from real personal data

### Week 2 — Organization
Deliverables:
- classification pipeline
- PARA category assignment
- summary generation
- embeddings and auto-linking

### Week 3 — Visualization
Deliverables:
- graph model
- exported JSON
- interactive graph view

### Week 4 — Productization
Deliverables:
- Streamlit app combining graph and QA
- deployment to public URL
- polished UX and final walkthrough

## 10. Deployment Architecture

### Recommended Deployment Target
- Streamlit Community Cloud or Hugging Face Spaces
- GitHub repository as the source of truth
- Environment variables for API keys
- Local file-based data storage for the first version

### Deployment Notes
- Keep the app stateless where possible
- Persist files in the repository or mounted storage
- Use a lightweight configuration layer for LLM provider selection

## 11. Risks and Mitigations

### Risk: LLM cost or API limits
Mitigation: support both Groq and Ollama so the project can run locally or with a free tier.

### Risk: Weak or noisy embeddings
Mitigation: start with a small, reliable local embedding model and tune similarity thresholds.

### Risk: Overly complex initial stack
Mitigation: build the simplest local-first version first, then expand.

### Risk: Hard-to-debug data pipeline
Mitigation: keep explicit JSON/Markdown artifacts at each stage.

## 12. Recommended MVP Scope
For the first production-ready version, prioritize:
- one-command capture
- automatic classification and summary
- semantic linking
- graph visualization
- natural-language Q&A
- one-click deployment

This MVP delivers the core promise of SecondSelf without overbuilding too early.

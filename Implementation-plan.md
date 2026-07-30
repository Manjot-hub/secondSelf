# SecondSelf Implementation Plan

## Purpose
This implementation plan translates the product vision in the problem statement and the system architecture into a phased delivery roadmap for building SecondSelf as a personal knowledge system.

## Guiding Principles
- Build the system in small, testable phases.
- Start with a local-first, simple architecture before adding complexity.
- Keep raw captures immutable and preserve human-readable artifacts at every stage.
- Prioritize a working MVP over over-engineering.

---

## Phase 1 — The Archivist (Foundation and Capture)

### Goal
Create the foundation for capturing notes, links, and files into a single system.

### Scope
- Create the project structure from scratch.
- Build one command or entry point that accepts a note, URL, or file.
- Generate a unique ID and timestamp for every capture.
- Store raw items in a persistent local store.
- Populate the system with at least 10 real items.

### Implementation Tasks
1. Scaffold the repository structure.
   - Create the app, src, data, db, and tests folders.
2. Implement the capture pipeline.
   - Accept input from CLI or Streamlit form.
   - Normalize incoming content into a common record format.
3. Build raw storage.
   - Save captures as JSON/Markdown files under data/raw/.
   - Keep metadata such as ID, timestamp, source type, and status.
4. Add basic validation and error handling.
   - Handle missing input, invalid URLs, and unreadable files gracefully.
5. Seed the system with real data.
   - Import at least 10 personal notes, links, or files.

### Deliverables
- Working capture entry point
- Raw storage layer
- Sample dataset of real captures
- Basic metadata model for each item

### Definition of Done
- A user can capture a note, link, or file through one command.
- Each item is stored with a unique ID and timestamp.
- The raw store can be inspected manually.

---

## Phase 2 — The Librarian (Organization and Intelligence)

### Goal
Teach the system to organize captures automatically using the PARA framework.

### Scope
- Auto-classify each capture into Projects, Areas, Resources, or Archives.
- Generate tags and one-line summaries.
- Compute embeddings for notes.
- Auto-link related notes without manual tagging.

### Implementation Tasks
1. Build the processing layer.
   - Read raw captures and transform them into processed notes.
2. Implement classification.
   - Use an LLM or heuristic rules to assign a PARA category.
3. Generate summaries and tags.
   - Produce concise summaries and keyword-style tags for each note.
4. Add embeddings.
   - Store embeddings for semantic similarity matching.
5. Implement auto-linking.
   - Compare notes by similarity and create relationship references.
6. Persist processed knowledge.
   - Save processed notes in data/wiki/ or structured metadata storage.

### Deliverables
- Processed knowledge records
- PARA classification output
- Summary and tag generation
- Embedding store and similarity-based linking

### Definition of Done
- New captures are automatically classified and summarized.
- Related notes are linked using semantic similarity.
- The system contains a structured “wiki” view of processed knowledge.

---

## Phase 3 — The Cartographer (Visualization)

### Goal
Make the knowledge visible and explorable as an interactive graph.

### Scope
- Convert notes and links into nodes and edges.
- Export graph data as JSON.
- Render an interactive, force-directed graph.
- Support hover details, drag, and zoom.

### Implementation Tasks
1. Build the graph model.
   - Define node and edge structures based on notes and relationships.
2. Implement graph construction.
   - Read notes and links from storage and assemble a graph.
3. Export graph data.
   - Generate JSON data for frontend rendering.
4. Build the visualization UI.
   - Render nodes and edges in a web interface with interaction support.
5. Add graph details.
   - Show titles, summaries, categories, and related note context on hover.

### Deliverables
- Graph builder module
- JSON export for visualization
- Interactive knowledge graph view

### Definition of Done
- The system can render a force-directed graph of stored knowledge.
- Users can inspect note details and navigate relationships visually.

---

## Phase 4 — The Oracle (Retrieval and Productization)

### Goal
Make the system useful for retrieval and public use.

### Scope
- Build natural-language question answering over the user’s own knowledge.
- Combine embeddings, source notes, and an LLM.
- Assemble everything into one Streamlit app.
- Deploy the app to a public URL.

### Implementation Tasks
1. Implement retrieval-augmented QA.
   - Retrieve relevant notes using embeddings and similarity search.
   - Pass retrieved context to an LLM for answer synthesis.
2. Build the unified Streamlit app.
   - Add capture, graph exploration, and QA experiences in one interface.
3. Add configuration and deployment support.
   - Use environment variables for API keys and model settings.
4. Prepare for deployment.
   - Ensure the app runs on a cloud platform such as Streamlit Community Cloud or Hugging Face Spaces.
5. Polish the experience.
   - Improve UX, error states, and documentation.

### Deliverables
- End-to-end Q&A flow over personal notes
- Unified Streamlit app
- Public deployment-ready build

### Definition of Done
- A user can ask a question and receive an answer grounded in their own stored knowledge.
- The app is deployed publicly and can be used without local setup.

---

## Cross-Cutting Workstreams

### Testing and Validation
- Add tests for capture normalization, processing logic, graph export, and QA retrieval.
- Validate with real sample data before each phase is considered complete.

### Documentation
- Maintain README instructions, architecture notes, and usage examples.
- Document the data model and storage layout clearly.

### Deployment Readiness
- Keep the app simple, stateless where possible, and easy to run locally.
- Support lightweight configuration for LLM providers and storage paths.

---

## Suggested Execution Order
1. Build capture and raw storage.
2. Add classification, summaries, and embeddings.
3. Implement auto-linking and graph export.
4. Deliver the Streamlit app and QA experience.
5. Deploy publicly and refine based on feedback.

---

## MVP Success Criteria
The first release should include:
- one-command capture for notes, links, and files
- automatic classification and summarization
- semantic linking between related notes
- interactive graph visualization
- natural-language Q&A over personal knowledge
- public deployment

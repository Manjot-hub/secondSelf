# SecondSelf Edge Cases and Corner Scenarios

## Purpose
This document records the key edge cases, failure conditions, and corner scenarios for the SecondSelf project so they can be planned for during implementation and testing.

## 1. Capture and Ingestion Edge Cases

### 1.1 Empty or invalid input
- Empty note submitted.
- URL is malformed or unreachable.
- File path does not exist.
- Unsupported file type is provided.

### 1.2 Duplicate or near-duplicate captures
- Same note captured twice.
- Same URL submitted multiple times.
- File uploaded twice with different names.

### 1.3 Large or unusual content
- Very long notes or files.
- Binary files or unreadable content.
- Files with unusual encodings.

### 1.4 Metadata and normalization issues
- Missing title or content.
- Special characters in titles.
- Whitespace-only input.

### 1.5 Capture pipeline failures
- Network failure while fetching a URL.
- File read permission denied.
- PDF or document extraction fails.
- Input parsing crashes for one item without stopping the whole batch.

---

## 2. Storage and Persistence Edge Cases

### 2.1 File system failures
- Data directory does not exist.
- Permission denied while writing files.
- Disk full or storage quota exceeded.

### 2.2 Corrupt or partial data
- JSON file is malformed.
- Markdown note is partially written.
- Metadata record is missing required fields.

### 2.3 Concurrent writes
- Two captures processed at the same time.
- Same note ID generated twice.
- File overwrite conflict.

### 2.4 Data migration and schema changes
- Existing data uses an older schema.
- New fields added to records and older items lack them.

### 2.5 Duplicate IDs or inconsistent linking
- ID collision after restart or import.
- Relationship references point to missing notes.

---

## 3. Classification and Processing Edge Cases

### 3.1 Low-quality or ambiguous content
- Content is too short to classify confidently.
- Text is vague, noisy, or highly domain-specific.
- Content mixes multiple topics.

### 3.2 AI service failures
- LLM request times out.
- API key missing or invalid.
- Provider rate limit reached.
- Model returns invalid or incomplete output.

### 3.3 Classification mistakes
- Wrong PARA category assigned.
- Summary is too generic or inaccurate.
- Tags are irrelevant or missing.

### 3.4 Processing retries and partial results
- Processing starts but fails midway.
- A note is marked as processed even though summary generation failed.
- Retry logic should avoid duplicate side effects.

---

## 4. Embedding and Linking Edge Cases

### 4.1 Weak or missing embeddings
- Embedding model unavailable.
- Embedding generation fails for one note.
- Very short content produces unstable vectors.

### 4.2 Similarity threshold issues
- Too many related notes returned for a single item.
- Too few links created because threshold is too strict.
- Similar but unrelated notes are incorrectly linked.

### 4.3 Graph consistency issues
- Related note IDs reference deleted or missing nodes.
- Circular relationships are created.
- Self-links are introduced accidentally.

### 4.4 Scaling issues
- Large knowledge base makes similarity comparisons slow.
- Link generation becomes expensive as note count grows.

---

## 5. Graph Visualization Edge Cases

### 5.1 Invalid graph data
- Node references missing labels or summaries.
- Edge references nonexistent nodes.
- JSON export structure is malformed.

### 5.2 Visualization overload
- Too many nodes make the graph unreadable.
- Very dense clusters reduce usability.
- Rendering becomes slow in the browser.

### 5.3 Interaction issues
- Hover details fail for some nodes.
- Zoom and drag interactions become unstable on large graphs.
- Graph layout produces overlapping or confusing clusters.

---

## 6. Question Answering Edge Cases

### 6.1 No relevant context found
- The question does not match any stored notes.
- The retrieval step returns empty or weak results.

### 6.2 Ambiguous or broad questions
- The user asks a vague question.
- The system retrieves too many notes and produces noisy answers.

### 6.3 Contradictory or inconsistent knowledge
- Different notes contain conflicting facts.
- The system must avoid presenting uncertain information as fact.

### 6.4 Retrieval and model failures
- Embedding search fails.
- LLM returns unsupported output.
- Answer generation times out.

### 6.5 Hallucination risks
- The answer references knowledge not present in the source notes.
- The system should clearly ground answers in retrieved content.

---

## 7. Deployment and Environment Edge Cases

### 7.1 Missing configuration
- API keys not set.
- Model provider not configured.
- Environment variables missing or invalid.

### 7.2 Public deployment issues
- App fails to start in cloud hosting.
- File storage is not persistent across app restarts.
- App is stateless when user expects persistent local knowledge.

### 7.3 Dependency and runtime issues
- Python version mismatch.
- Required packages missing.
- Streamlit or browser frontend breaks in production.

---

## 8. Privacy and Security Edge Cases

### 8.1 Sensitive content handling
- Personal notes may contain private or sensitive information.
- The app should not expose data unintentionally.

### 8.2 Data leakage risks
- Answers may include private content in a public deployment context.
- Exported graph data may reveal sensitive knowledge.

### 8.3 Local file exposure
- File paths or filenames could reveal private information.
- Access controls should be considered for future versions.

---

## 9. UX and Product Edge Cases

### 9.1 Poor feedback during long operations
- Capture or processing takes time.
- The user needs clear loading or progress states.

### 9.2 Error visibility
- Failures should be understandable and actionable.
- Users should know whether a capture was stored, processed, or failed.

### 9.3 Incomplete onboarding
- First-time user does not know how to add content.
- The app should provide basic guidance for initial use.

---

## 10. Recommended Handling Strategy

For each edge case, the implementation should follow this pattern:
1. Detect the failure condition early.
2. Handle it gracefully without crashing the system.
3. Preserve the partial data when possible.
4. Surface a meaningful user-facing message.
5. Log the error for debugging and future improvement.

## 11. Priority Order

### High priority
- Empty or invalid input
- Duplicate captures
- Storage write failures
- LLM/API failures
- Broken links in graph data
- Missing context in Q&A

### Medium priority
- Large file handling
- Dense graph rendering
- Ambiguous classification
- Partial processing retries

### Lower priority
- Advanced UX polish
- Non-critical formatting issues
- Rare deployment edge cases

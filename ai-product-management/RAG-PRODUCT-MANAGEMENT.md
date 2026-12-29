# RAG Product Management

Retrieval-augmented generation is a product capability, not just a vector database connected to a model. Product quality depends on whether the right, current, permissioned evidence is retrieved and used appropriately.

## 1. Define the knowledge task

- Who asks the question and what decision or task follows?
- Which sources are authoritative?
- Which documents or records may the user access?
- How current must the information be?
- What should happen when sources conflict or no evidence is found?
- Is a generated answer needed, or would search/filtering be safer?

## 2. Product dimensions of a RAG system

| Layer | Product questions |
|---|---|
| Source onboarding | Which systems are included, who owns them and are they authoritative? |
| Ingestion | How are updates, deletion, duplication and access changes reflected? |
| Chunking and metadata | Does segmentation preserve meaning, source identity and permissions? |
| Embedding and indexing | How are language, document types and version changes handled? |
| Retrieval | Does the system find the correct evidence for the user's question? |
| Reranking | Does the final evidence set prioritise the most useful passages? |
| Generation | Does the answer stay grounded and show appropriate uncertainty? |
| User experience | Can users inspect evidence, challenge results and report gaps? |
| Governance | Are access, retention, provenance and audit controls enforced? |

## 3. Evaluate retrieval and generation separately

**Retrieval evaluation**
- Recall@k: does the relevant evidence appear in the retrieved set?
- Precision@k: how much of the retrieved set is relevant?
- Ranking quality: are the most useful sources near the top?
- Permission correctness: are inaccessible documents excluded?
- Freshness: are updated or deleted sources reflected in the index?

**Answer evaluation**
- Groundedness: are claims supported by retrieved evidence?
- Answer relevance: does the answer address the actual user question?
- Citation correctness: do citations point to the source that supports the claim?
- Completeness: are critical parts of the answer missing?
- Abstention: does the system say when evidence is insufficient?
- Contradiction handling: does it surface conflict instead of inventing resolution?

Metrics should be selected and defined for the use case. A high retrieval score does not guarantee a useful or grounded answer.

## 4. RAG acceptance scenarios

Test:
- A question with a clear answer in one source.
- A question requiring multiple sources.
- No answer in the corpus.
- Conflicting documents.
- A stale or superseded document.
- A document the user is not authorised to access.
- A deletion or access-revocation event.
- A prompt injection attempt inside a retrieved document.
- Similar terminology with different business meanings.
- A question outside the product's intended scope.

## 5. Product controls

- Source-level access enforcement, not merely prompt instructions.
- Traceability to document/version and relevant passage.
- Clear source freshness and ownership.
- Deletion and access-change propagation.
- Safe handling of conflicting and missing evidence.
- Feedback capture linked to retrieval and answer traces.
- Fallback to search, manual process or escalation.

## 6. RAG product measures

- Retrieval recall and precision at an agreed k.
- Grounded answer rate under a task-specific rubric.
- Citation correctness.
- Unsupported-claim and abstention behaviour.
- Permission leakage rate (critical guardrail).
- Freshness lag and indexing failure rate.
- User task success, correction and escalation.
- Cost and latency per successful answer.

## 7. Common product mistakes

- Measuring only answer fluency.
- Treating document ingestion volume as knowledge coverage.
- Ignoring ownership and content lifecycle.
- Assuming vector similarity is equivalent to relevance.
- Failing to propagate source permissions.
- Using citations as decoration rather than evidence.
- Not testing "I don't know" behaviour.

## Further reading

Use provider documentation for current implementation details. This guide is intended to help Product Managers define product outcomes and acceptance criteria, not prescribe a particular retrieval architecture.

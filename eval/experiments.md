# Experiments and Evaluation

## 1. Project Overview

The Campus Student Help Desk uses PDF document retrieval and Gemini API-based question answering to answer student queries using official Northfield Institute documents.

The system is evaluated based on:
- Answer correctness.
- Source citation correctness.
- Correct handling of unsupported questions.

## 2. Experiment 1: PDF Chunking Improvement

### Objective

To improve document chunking so that relevant information can be retrieved accurately while preserving document names and page numbers.

### Before Improvement

- The initial chunking approach split PDF text using paragraph breaks.
- It generated 6 chunks from 6 PDF pages.
- Some chunks were large and could contain multiple unrelated sections.

### After Improvement

- The chunking approach was improved to process text line by line.
- Nearby lines are grouped together.
- Long lines are split at sentence or word boundaries.
- Document names and page numbers are preserved in every chunk.
- The improved version generated 16 chunks.
- Largest chunk size: 998 characters.
- Chunks exceeding 1000 characters: 0.

### Result

The improved chunking approach produced smaller, more manageable chunks for document retrieval.

## 3. Experiment 2: Document Retrieval

### Objective

To check whether the retriever selects the correct document and page for different student questions.

### Test Results

| Question | Expected Document | Retrieved Page | Result |
|---|---|---:|---|
| Third-week tuition fee refund | Fee and Refund Policy | 1 | Correct |
| Minimum attendance | AC-07 Attendance Circular | 1 | Correct |
| Photocopy cost | EX-03 Examination Circular | 1 | Correct |
| B.Tech degree credits | Academic Regulations | 3 | Correct |
| Clause 4.3 passing marks | Academic Regulations | 1 | Correct |
| Examination session timings | EX-03 Examination Circular | 1 | Correct |
| Late fee for 12 days | Fee and Refund Policy | 1 | Correct |
| CGPA conversion formula | Academic Regulations | 2 | Correct |
| Attendance condonation rules | AC-07 Attendance Circular | 1 | Correct |
| Dean Academics phone number | Not available | 1 | Needs improvement |

### Observation

The retriever selected the expected document and page for all 9 supported topics.

For the unsupported phone-number question, it still returned a document with a low similarity score. This shows that retrieving a document does not always mean that the answer exists in that document.

## 4. Planned Improvement

The next improvement is to introduce an answerability check.

The system should:
- Check whether retrieved content actually supports the question.
- Avoid generating unsupported information.
- Return "I don't know" when evidence is insufficient.
- Provide citations only when supporting information is available.

## 5. Conclusion

The chunking improvement increased the number of chunks from 6 to 16 and kept all chunks within the 1000-character limit.

The retrieval experiment showed correct document and page selection for the 9 supported questions. Further improvements are needed to handle unsupported questions reliably.

Final answer accuracy and source evaluation will be recorded after testing the completed question-answering pipeline.
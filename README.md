AI Study Assistant Agent 🎓
A premium, interactive AI study assistant dashboard built with **Python**, **Streamlit**, and the **Gemini API**. It helps students save time by summarizing notes, explaining difficult concepts, testing comprehension with interactive multiple-choice quizzes, and creating memory-boosting flashcards.
## 🚀 Features
1. **💬 Study Chat**: Chat with an AI tutor directly over your notes. Supports conversational Q&A, chat history persistence, and log exporting.
2. **📝 Note Summarizer**: Instantly summarize long notes. Choose your summary format (Standard Guide, Conceptual Outline, Actionable Points) and length (Short, Medium, Long).
3. **🧠 Interactive Quizzes**: Generate customized Multiple-Choice Question (MCQ) quizzes from your document. Features:
   - Interactive options selection
   - Score calculation and progress indicators
   - Immediate color-coded correctness feedback
   - Contextual explanations for every question
4. **🎴 Visual Flashcards**: Study key vocabulary, facts, and formulas using high-fidelity flip cards styled with smooth CSS hover and reveal transitions.
5. **💡 Concept Explainer**: Input any tricky concept and choose from 4 learning styles:
   - *ELI5 (Explain Like I'm 5)*: Very simple wording and analogies.
   - *Analogy & Metaphors*: Relate it to real-world objects.
   - *Technical Deep Dive*: Structurally complete, detailed explanations.
   - *Socratic/Conceptual Breakdown*: Guided deconstructive thinking.
---
## 🛠️ Tech Stack & Requirements
- **Streamlit**: Web Application Frontend
- **Google Generative AI SDK**: Connection to Gemini Models
- **pypdf**: PDF text extraction
- **python-dotenv**: Environment configuration
---
## 💻 How to Run the Project
### 1. Set Up Your Environment
Create a virtual environment and activate it:
```bash
python -m venv venv
venv\Scripts\activate   # On Windows
# source venv/bin/activate  # On macOS/Linux
```
### 2. Install Dependencies
```bash
pip install -r requirements.txt
```
### 3. Configure API Key
Create a file named `.env` in the root folder (or use the provided template `.env`) and add your Gemini API Key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```
*Note: If you don't use a `.env` file, you can type your API Key directly inside the app's sidebar!*
### 4. Run the Streamlit App
Start the development server:
```bash
streamlit run app.py
```
This will open the app in your default web browser (typically at `http://localhost:8501`).

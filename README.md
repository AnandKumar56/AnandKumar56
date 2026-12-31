<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/hero-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/hero-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/hero-desktop.png">
  <img src="./assets/hero-desktop.gif" alt="Anand Kumar Dalwaie — Applied AI and software. A model, database and application are connected by an animated signal." width="100%">
</picture>

I'm **Anand Kumar Dalwaie**, an AI & Data Science graduate (2025). I train models, connect them to APIs and build applications around them. My recent work explores grounded LLMs, agent workflows and automation.

[Portfolio](https://anand-dev-amber.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/anandkumardalwaie/) · [Email](mailto:anandkumardalwaie1@gmail.com)

Open to AI/ML, GenAI and software engineering opportunities.

<div align="center">
  <a href="https://github.com/AnandKumar56">
    <img src="./game.gif" alt="Animated space shooter representing GitHub contribution activity" width="100%">
  </a>
</div>

## Selected work

### [Ischemic Stroke Prediction](https://github.com/AnandKumar56/stroke-prediction-deep-fusion)

**Final-year B.Tech project · Team of four**

Compared CNN, LSTM and hybrid CNN–LSTM classifiers for stroke prediction. My contribution focused on model training, evaluation and Django integration.

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/stroke-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/stroke-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/stroke-flow.png">
  <img src="./assets/stroke-flow.gif" alt="Saved notebook test accuracy: CNN 78.0%, LSTM 78.4%, CNN-LSTM 90.5% on a resampled split. These are not clinical performance measurements." width="100%">
</picture>

<sub>Recorded notebook results on 2,000 test rows. Resampling with replacement was performed before splitting, so duplicate samples may cross the split and inflate accuracy. These are exploratory results.</sub>

**Stack:** TensorFlow, Keras, Django

[Training notebook](https://github.com/AnandKumar56/stroke-prediction-deep-fusion/blob/main/BACKEND/Ischemic_Stroke.ipynb) · [Prediction integration](https://github.com/AnandKumar56/stroke-prediction-deep-fusion/blob/main/FRONTEND/webapp/views.py)

### [Disease Outbreaks Prediction](https://github.com/AnandKumar56/Prediction-of-Disease-Outbreaks-Using-ML)

**TechSaksham internship · Edunet Foundation**

Trained three linear SVM classifiers and brought them together in Streamlit for individual disease classification. Each model accepts a different set of input features.

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/disease-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/disease-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/disease-flow.png">
  <img src="./assets/disease-flow.gif" alt="Diabetes uses 8 input features, heart disease uses 13 and Parkinson’s uses 22. One model is selected per prediction." width="100%">
</picture>

**Stack:** Python, scikit-learn, Streamlit

[App](https://disease-prediction-outbreaks.streamlit.app/) · [Prediction code](https://github.com/AnandKumar56/Prediction-of-Disease-Outbreaks-Using-ML/blob/main/app.py)

<sub>Both health projects are educational prototypes, not clinically validated diagnostic systems.</sub>

### [AirHabit](https://github.com/AnandKumar56/airhabit)

**Full-stack environmental AI · Hack2Skill challenge**

Builds household routines from air-quality data. A deterministic CPCB calculator supplies the values, and a numeric guardrail checks the Gemini-generated plan against them.

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/airhabit-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/airhabit-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/airhabit-flow.png">
  <img src="./assets/airhabit-flow.gif" alt="System flow from WAQI or Open-Meteo to deterministic CPCB calculation, then Gemini guidance with a numerical guardrail." width="100%">
</picture>

**Stack:** React, TypeScript, Express, Gemini, Vitest

[App](https://airhabit-fawn.vercel.app/) · [Guardrail implementation](https://github.com/AnandKumar56/airhabit/blob/main/server/services/planGuardrail.ts) · [Architecture](https://github.com/AnandKumar56/airhabit/blob/main/docs/ARCHITECTURE.md)

### [Disha — voter education](https://github.com/AnandKumar56/Disha)

**Full-stack civic technology · Google PromptWars / Hack2Skill**

An English/Hindi guide to India's election process, with eligibility and registration guidance. The Gemini civic assistant runs behind an Express backend that handles validation and rate limiting.

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/disha-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/disha-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/disha-flow.png">
  <img src="./assets/disha-flow.gif" alt="Choose a voter journey, explore eligibility and official registration links, or ask the bilingual Gemini assistant." width="100%">
</picture>

**Stack:** React, TypeScript, Express, Gemini

[App](https://disha-green.vercel.app/) · [Backend implementation](https://github.com/AnandKumar56/Disha/blob/main/server.ts)

## Applied AI & automation

### [Gemini SQL Assistant](https://github.com/AnandKumar56/gemini-sql-assistant)

Natural-language questions to SQL queries, executed against a sample SQLite database with results and query explanations.

<details>
<summary>Watch a sample SQL query</summary>

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/sql-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/sql-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/sql-example.png">
  <img src="./assets/sql-example.gif" alt="Recorded sample query SELECT COUNT(*) FROM Naresh_it_employee1 returns six employees." width="100%">
</picture>

[App](https://anandkumar56-gemini-sql-assistant.streamlit.app/) · [SQL implementation](https://github.com/AnandKumar56/gemini-sql-assistant)

</details>

### [Agentic RAG Chatbot](https://github.com/AnandKumar56/agentic-ai-rag-chatbot)

A document-grounded assistant using LangGraph, Pinecone and FastAPI, with retrieval, citations, answer grading and out-of-scope refusal.

<details>
<summary>Explore the retrieval pipeline</summary>

<picture>
  <source media="(max-width: 600px) and (prefers-reduced-motion: reduce)" srcset="./assets/rag-mobile.png">
  <source media="(max-width: 600px)" srcset="./assets/rag-mobile.gif">
  <source media="(prefers-reduced-motion: reduce)" srcset="./assets/rag-flow.png">
  <img src="./assets/rag-flow.gif" alt="Retrieve document context, generate and grade an answer, or refuse when the question falls outside the source." width="100%">
</picture>

The repository includes a [benchmark](https://github.com/AnandKumar56/agentic-ai-rag-chatbot/blob/main/README.md) that records a refusal when the answer falls outside the knowledge source.

</details>

**[College NLP chatbot](https://github.com/AnandKumar56/Implementation_of_Chatbot_Using_NLP)** · [App](https://mychatbot-ai.streamlit.app/)
An intent classifier built with TF-IDF, logistic regression and Streamlit.

**[Student Query Assistant](https://github.com/AnandKumar56/AI-Powered-Student-Query-Assistant)** · [App](https://ai-powered-student-query-assistant-zeta.vercel.app/)
A technical interview tutor built around an n8n webhook, model fallback and Google Sheets logging.

**[Carousel rendering service](https://github.com/AnandKumar56/carousel-automation)**
A Playwright-based JSON-to-PNG service with fixed output dimensions, serialized rendering and overflow checks.

<details>
<summary>Research & experiments</summary>

**[Agent network routing](https://github.com/AnandKumar56/agent-network-routing)** — A Python routing research prototype with deduplication, hard filters and measured DEV benchmarks. The delivery service remains at the design stage.

</details>

## Engineering toolkit

**Machine learning** · Python, TensorFlow/Keras, scikit-learn, Pandas, NumPy

**Generative AI** · Gemini, LangGraph, retrieval-augmented generation, Pinecone

**Full-stack & data** · React, TypeScript, Express, Django, FastAPI, SQL, SQLite, Streamlit

**Engineering & automation** · Git, n8n, Playwright, Vitest, Vercel, Google Cloud

## Learning & credentials

[Google Skills](https://www.skills.google/public_profiles/34472381-5383-4003-9831-ae97facedff1) · [Credly](https://www.credly.com/users/anand-kumar-dalwaie/badges/credly)

<p><a href="https://www.credly.com/badges/8539b7a8-1f1d-4618-8099-b6a7fb9aa78f"><img src="./assets/gemini.png" width="120" alt="Google Cloud · Build Real World AI Applications with Gemini and Imagen"></a> &nbsp; <a href="https://www.credly.com/badges/299cd179-a85f-45fc-be95-59c8729636d7"><img src="./assets/document-ai.png" width="120" alt="Google Cloud · Automate Data Capture at Scale with Document AI"></a></p>

<p><a href="https://www.credly.com/badges/8048a46e-42db-4788-b837-2b0296586189"><img src="./assets/ibm.png" width="120" alt="IBM SkillsBuild · Artificial Intelligence Fundamentals"></a> &nbsp; <a href="https://www.credly.com/badges/2b67115a-de58-49ab-aae1-f93b0045f735"><img src="./assets/azure.png" width="120" alt="Microsoft Certified · Azure Fundamentals"></a></p>

**Education:** B.Tech, Artificial Intelligence & Data Science (AITS Tirupati, 2022–2025); Diploma, Computer Science & Engineering (2019–2022).

[Browse my repositories](https://github.com/AnandKumar56?tab=repositories) · [More about me](https://anand-dev-amber.vercel.app/)

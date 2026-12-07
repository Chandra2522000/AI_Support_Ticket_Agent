

\# AI-Powered Support Ticket Resolution Agent



An intelligent customer support automation system that uses AI agents, Retrieval-Augmented Generation (RAG), and Large Language Models to classify customer issues, research solutions, generate responses, and identify tickets requiring human support.



\## Project Overview



The AI Support Ticket Resolution Agent automates the customer support workflow using multiple specialized AI agents.



The system analyzes customer messages, identifies ticket categories and priorities, retrieves relevant information from a knowledge base, generates recommended resolutions, and determines whether human intervention is required.



\## Key Features



\- AI-powered ticket classification

\- Automatic priority detection

\- RAG-based knowledge retrieval

\- FAISS vector database

\- AI-generated resolution recommendations

\- Automated customer response generation

\- Human escalation detection

\- SQLite ticket management

\- Ticket history and search

\- Ticket status management

\- Interactive analytics dashboard



\## Technology Stack



\- Python

\- LangChain

\- LangGraph

\- Retrieval-Augmented Generation (RAG)

\- FAISS

\- Ollama

\- Llama 3.2 (1B)

\- Sentence Transformers

\- Streamlit

\- SQLite

\- Pandas



\## Multi-Agent Workflow



1\. Ticket Classification Agent

2\. Research Agent

3\. Resolution Agent

4\. Customer Response Agent

5\. Escalation Agent



\## Project Architecture



Customer Support Message

&#x20;         |

&#x20;         v

Ticket Classification Agent

&#x20;         |

&#x20;         v

Research Agent (RAG + FAISS)

&#x20;         |

&#x20;         v

Resolution Agent

&#x20;         |

&#x20;         v

Customer Response Agent

&#x20;         |

&#x20;         v

Escalation Agent

&#x20;         |

&#x20;         v

SQLite Database

&#x20;         |

&#x20;         v

Streamlit Dashboard



\## Project Structure



AI\_Support\_Ticket\_Agent/

|

|-- agents/

|-- database/

|-- data/

|   |-- knowledge\_base/

|   |-- support\_tickets.csv

|

|-- rag/

|-- utils/

|-- app.py

|-- requirements.txt

|-- README.md

|-- .gitignore



\## Installation and Setup



\### 1. Clone the repository



git clone https://github.com/YOUR\_USERNAME/AI\_Support\_Ticket\_Agent.git



cd AI\_Support\_Ticket\_Agent



\### 2. Create a virtual environment



python -m venv venv



\### 3. Activate the environment



Windows:



venv\\Scripts\\activate



\### 4. Install dependencies



pip install -r requirements.txt



\### 5. Install Ollama



Download Ollama from:



https://ollama.com/



\### 6. Download the LLM



ollama pull llama3.2:1b



\### 7. Build the FAISS vector database



python rag/vector\_store.py



\### 8. Run the application



streamlit run app.py --server.fileWatcherType none



\## Sample Test Cases



| Customer Issue | Category | Priority |

|---|---|---|

| Forgot password | Account | High |

| Duplicate payment | Billing | Critical |



\## Database



SQLite stores customer tickets, classifications, recommended resolutions, responses, escalation information, and ticket statuses.



\## Future Enhancements



\- Email notification integration

\- Human support agent interface

\- Advanced ticket analytics

\- Multi-language support

\- Cloud deployment



\## Author



Chandraleka R



\## License



This project is created for educational and portfolio purposes.




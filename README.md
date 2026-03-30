AI Podcast Producer Agent
An end-to-end multi-agent AI system that turns a single topic into a full podcast episode: research, scripting, audio synthesis, and even RSS feeds—all automated.

Overview
Imagine feeding it a topic like "The Future of AI in Agriculture," and out pops a polished episode complete with research-backed script, realistic voiceover audio, and a ready-to-publish RSS feed. This project orchestrates LLMs, automation, and a sleek web UI to mimic a real AI-powered production studio. No more manual grunt work.

Key Features
Topic-to-episode generation in one go

Multi-agent workflow (research → script → TTS → RSS)

Structured, engaging podcast scripts from AI

High-quality text-to-speech audio

Auto-generated RSS feeds for instant publishing

Intuitive Streamlit UI + HTML landing page

System Flow
text
User Topic → Research Agent → Script Agent → TTS Agent → RSS Agent → Episode Ready!
Each agent handles its slice, chaining seamlessly for pro results.

Tech Stack
Python core

Streamlit for the interactive UI

Google Gemini API (primary LLM; OpenAI optional)

gTTS for natural-sounding speech

BeautifulSoup/Requests for research scraping

Feedgen for RSS magic

Project Layout
text
.
├── app.py          # Main Streamlit dashboard
├── main.py         # Orchestrates the agent pipeline
├── config.py       # API keys and settings
├── agents/         # Modular agents
│   ├── research_agent.py
│   ├── script_agent.py
│   ├── tts_agent.py
│   └── rss_agent.py
├── index.html      # Slick landing page
├── requirements.txt
└── README.md
Quick Setup
API Warning: Never hardcode keys—use a .env file!

text
OPENAI_API_KEY=your_key_here
GEMINI_API_KEY=your_gemini_key
Add .env to .gitignore.

Clone: git clone https://github.com/your-username/AI-Podcast-Producer.git && cd AI-Podcast-Producer

Install: pip install -r requirements.txt

Run: streamlit run app.py

Open: http://localhost:8501

Demo Workflow
Type a topic (e.g., "Quantum Computing Breakthroughs").

Research agent pulls fresh context.

Script agent crafts intro, segments, and outro.

TTS turns it into audio (playable right in the UI).

RSS agent bundles it for your feed.
Download script, MP3, and RSS—episode complete!

Pro Tip: Needs internet for APIs; longer scripts take more time to synthesize.

Room to Grow
Voice cloning and multi-language TTS

Smarter editing tools pre-publish

Deploy to Render or Hugging Face for sharing

Agent memory for multi-episode series

Advanced LLMs for even richer content

Why Build This?
Streamlines solo podcasting, demos multi-agent AI in action, and scales to real media workflows. Ideal for portfolios, side hustles, or AI research.

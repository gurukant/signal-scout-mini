signal-scout-mini

signal-scout-mini is a lightweight prototype for signal scouting: pulling content from Substack + GitHub, embedding and clustering it, and ranking items to surface emerging themes.

Think of it as a toy “Market Synthesizer” — a radar for spotting edge-case ideas across the web.

🚀 Features

Fetches Substack essays (RSS) & GitHub repos (via search API)

Cleans + merges into a single corpus

Embeds text using sentence-transformers

Clusters with scikit-learn KMeans

Ranks signals by recency + richness + stars

Prints top items per cluster for quick scanning

📂 Repo structure
signal-scout-mini/
├─ src/
│  ├─ fetch_substack.py   # Fetch Substack RSS posts
│  ├─ fetch_github.py     # Fetch GitHub repos by keyword
│  ├─ prep_corpus.py      # Combine into single dataset
│  ├─ embed_cluster.py    # Embed + cluster corpus
│  └─ rank_signals.py     # Score + rank items in clusters
│
├─ data_raw/              # Raw fetched data (JSON)
├─ data_proc/             # Processed/clustered/ranked data
├─ requirements.txt
└─ .gitignore

⚙️ Setup
1. Clone repo
git clone https://github.com/gurukant/signal-scout-mini.git
cd signal-scout-mini

2. Create virtual environment
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip

3. Install dependencies
pip install -r requirements.txt

🧪 Pipeline (step by step)
# 1. Fetch feeds
python src\fetch_substack.py
python src\fetch_github.py

# 2. Prep corpus
python src\prep_corpus.py

# 3. Embed + cluster
python src\embed_cluster.py

# 4. Rank signals
python src\rank_signals.py


Outputs:

data_raw/ → raw JSON from Substack/GitHub

data_proc/corpus.json → unified dataset

data_proc/clustered.json → items grouped into clusters

data_proc/ranked.json → clusters with scores, sorted

📊 Example Output

Here’s a real run (Sep 2025):

Cluster 0:
  github: clown456957/IndoBERTvsSVM                score=0.8000
  github: RogerioMatos75/Starter_Kit_IA_Agente     score=0.7759
  github: gaurav1nemani/Customer-Support-AI-Agent  score=0.7639

Cluster 1:
  substack: America is getting the economy we voted for   score=0.5511
  substack: Europe's crusade against air conditioning...  score=0.5385
  substack: AI and jobs, again                           score=0.5377

Cluster 2:
  github: cryptokid980/homelab-2-prod-ai-golden-path  score=0.8002
  github: sh4dowkey/STEGANOGRAPHY                     score=0.7639
  github: Cheirtamn/Discord-Raider                    score=0.7459

Cluster 3:
  github: buildroot/buildroot                        score=0.8877
  github: abhisheksr01/spring-boot-microservice...   score=0.6207
  github: CyanAutomation/judokon                     score=0.5664

Cluster 4:
  github: RektDSL/hate-crime-data-mining             score=0.6275
  substack: At least five interesting things... #6   score=0.6157
  substack: At least five interesting things... #68  score=0.5705

Cluster 5:
  substack: Did RFK just take away your cancer...    score=0.5139
  github: RHEcosystemAppEng/RHDH-templates           score=0.5052
  github: niklinque/wplace-tomsk                     score=0.5013


👉 Even in this toy run:

Cluster 0 groups applied AI agent repos.

Cluster 1 groups economic commentary Substack posts.

Cluster 3 groups developer infra repos.

This shows how the pipeline surfaces themes across sources.

🧹 Notes

GitHub API limits: 60 req/hr without a token. Set $env:GITHUB_TOKEN to raise limit to 5,000/hr.

UTF-8 only: All text files saved in UTF-8.

Extendable: Add new fetchers (Hacker News, Reddit, Twitter/X).


👤 Author

Abhinav Yadav

LinkedIn : https://www.linkedin.com/in/abhinavyadav25

GitHub : https://github.com/gurukant 
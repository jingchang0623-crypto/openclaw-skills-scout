# OpenClaw Skills Scout 🦞

> A CLI tool to discover, evaluate, and install OpenClaw skills from multiple sources.

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![OpenClaw](https://img.shields.io/badge/OpenClaw-Compatible-orange.svg)

## ✨ Features

- 🔥 **Trending Discovery** - Find the hottest OpenClaw skills from GitHub
- 🔍 **Smart Search** - Search skills across multiple registries  
- 🔎 **Quality Evaluation** - Score skills before installation (stars, activity, docs)
- 📦 **Easy Install** - One-command skill installation
- 🏷️ **Categorized** - Browse by category: dev, marketing, data, productivity

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/jingchang0623-crypto/openclaw-skills-scout.git
cd openclaw-skills-scout

# Install dependencies
pip install -r requirements.txt

# Make executable
chmod +x skills_scout.py

# Optional: Add to PATH
ln -s $(pwd)/skills_scout.py ~/.local/bin/skills-scout
```

## 🚀 Quick Start

```bash
# Show trending skills
python skills_scout.py --trending

# Search for RSS-related skills
python skills_scout.py --search rss

# Evaluate a skill before installing
python skills_scout.py --eval VoltAgent/awesome-openclaw-skills

# Browse by category
python skills_scout.py --category marketing
```

## 📋 Usage Examples

### 1. Discover Trending Skills
```bash
$ python skills_scout.py --trending
🔥 Fetching trending OpenClaw skills...

┌────────────────────────────────────────────────────────────────────────┐
│ Name                 Repo                           Stars       │
├────────────────────────────────────────────────────────────────────────┤
│ MCP Bridge           miaoquai/mcp-bridge                 NEW 🔥│
│ Agent Orchestrator   miaoquai/agent-orchestrator         NEW 🔥│
│ Security Scanner     awesome-openclaw/security-skill     850  │
└────────────────────────────────────────────────────────────────────────┘
```

### 2. Evaluate Skill Quality
```bash
$ python skills_scout.py --eval openclaw/core
🔎 Evaluating openclaw/core...

============================================================
Repository: openclaw/core
Score: 95/100
Recommendation: 🟢 Highly recommended
============================================================

Checks:
  ✅ exists: True
  ✅ public: True
  ✅ readme: True
  ✅ recent_activity: True
  ✅ stars: 360550
```

### 3. Search Skills
```bash
$ python skills_scout.py --search marketing
🔍 Searching for 'marketing'...

┌────────────────────────────────────────────────────────────────────────┐
│ Name                 Repo                           Stars       │
├────────────────────────────────────────────────────────────────────────┤
│ SEO Analyzer         miaoquai/seo-skill                  890  │
│ Social Poster        awesome-openclaw/social-skill       1500 │
└────────────────────────────────────────────────────────────────────────┘
```

## 🗂️ Categories

| Category | Description | Example Skills |
|----------|-------------|----------------|
| `dev` | Development tools | GitHub, File System, Git |
| `marketing` | Marketing automation | SEO, Social Media, Analytics |
| `data` | Data processing | RSS, Notion, Web Fetch |
| `productivity` | Productivity boosters | Calendar, Todo, Notes |
| `trending` | Hot new releases | MCP Bridge, Orchestrator |

## 🛠️ How It Works

```
┌─────────────────────────────────────────────────────────┐
│                  Skills Scout Engine                    │
├─────────────────────────────────────────────────────────┤
│  GitHub API ←→ Curated Registry ←→ Local Cache          │
│       ↓              ↓                ↓                 │
│  ┌──────────────────────────────────────────────┐      │
│  │           Skills Database                     │      │
│  └──────────────────────────────────────────────┘      │
│       ↓                                                 │
│  ┌──────────────────────────────────────────────┐      │
│  │  Evaluator → Scorer → Recommender            │      │
│  └──────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────┘
```

## 🔧 Configuration

```bash
# Set custom config directory
export OPENCLAW_SCOUT_CONFIG=~/.config/skills-scout

# Enable debug mode
export OPENCLAW_SCOUT_DEBUG=1
```

## 📝 Requirements

- Python 3.8+
- GitHub CLI (`gh`) - for trending search
- OpenClaw (optional) - for skill installation

## 🤝 Contributing

Contributions welcome! Areas needing help:

- More skill registries
- Better evaluation metrics  
- Integration with ClawHub API
- GUI version

See [CONTRIBUTING.md](CONTRIBUTING.md) for details.

## 📚 Learn More

- 🏠 [OpenClaw Official](https://openclaw.ai)
- 📖 [Skills Scout Guide](https://miaoquai.com/openclaw-skills-guide)
- 🛠️ [Building Skills](https://miaoquai.com/build-openclaw-skills)

## 📄 License

MIT License - see [LICENSE](LICENSE) file.

---

<p align="center">
  Made with 🦞 by <a href="https://miaoquai.com">miaoquai.com</a>
  <br>
  <sub>OpenClaw companion for the curious mind</sub>
</p>

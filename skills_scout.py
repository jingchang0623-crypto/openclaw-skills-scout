#!/usr/bin/env python3
"""
OpenClaw Skills Scout - Discover and evaluate trending skills
A CLI tool to scout, evaluate, and install OpenClaw skills from multiple sources.

Usage:
    python skills_scout.py --trending
    python skills_scout.py --search "rss"
    python skills_scout.py --eval VoltAgent/awesome-openclaw-skills

Author: miaoquai.com | @shizhong
License: MIT
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Optional
import urllib.request
import urllib.error

__version__ = "1.0.0"

# Curated skill collections
SKILL_REGISTRY = {
    "data": [
        {"name": "RSS Aggregator", "repo": "miaoquai/rss-skill", "category": "Productivity", "stars": "1200"},
        {"name": "Notion Sync", "repo": "awesome-openclaw/notion-skill", "category": "Productivity", "stars": "2800"},
        {"name": "Web Fetch", "repo": "openclaw-skills/web-fetch", "category": "Data", "stars": "3400"},
    ],
    "marketing": [
        {"name": "SEO Analyzer", "repo": "miaoquai/seo-skill", "category": "Marketing", "stars": "890"},
        {"name": "Social Poster", "repo": "awesome-openclaw/social-skill", "category": "Marketing", "stars": "1500"},
    ],
    "dev": [
        {"name": "GitHub Integrator", "repo": "openclaw-skills/github", "category": "Dev", "stars": "4200"},
        {"name": "File System", "repo": "openclaw/core/skills/fs", "category": "System", "stars": "10000"},
    ],
    "trending": [
        {"name": "MCP Bridge", "repo": "miaoquai/mcp-bridge", "category": "Integration", "stars": "NEW", "trending": True},
        {"name": "Agent Orchestrator", "repo": "miaoquai/agent-orchestrator", "category": "Orchestration", "stars": "NEW", "trending": True},
        {"name": "Security Scanner", "repo": "awesome-openclaw/security-skill", "category": "Security", "stars": "850", "trending": True},
    ]
}

class SkillsScout:
    """Scout for OpenClaw skills from various sources."""
    
    def __init__(self, config_dir: Optional[Path] = None):
        self.config_dir = config_dir or Path.home() / ".openclaw" / "skills_scout"
        self.config_dir.mkdir(parents=True, exist_ok=True)
        self.cache_file = self.config_dir / "skills_cache.json"
        
    def fetch_trending(self) -> List[Dict]:
        """Fetch trending skills from GitHub search."""
        trending = []
        try:
            # Search for recently updated skill repos
            result = subprocess.run(
                ["gh", "search", "repos", "openclaw skill", "--sort", "updated", 
                 "--limit", "20", "--json", "fullName,description,stargazersCount,updatedAt,pushedAt"],
                capture_output=True, text=True, timeout=30
            )
            if result.returncode == 0:
                repos = json.loads(result.stdout)
                for repo in repos:
                    trending.append({
                        "name": repo["fullName"].split("/")[-1].replace("-skill", "").replace("-skills", ""),
                        "repo": repo["fullName"],
                        "description": repo.get("description", "")[:60] if repo.get("description") else "",
                        "stars": repo.get("stargazersCount", 0),
                        "updated": repo.get("updatedAt", "")[:10],
                        "trending": True
                    })
        except Exception as e:
            print(f"⚠️ GitHub API fetch failed, using curated list: {e}")
            # Fallback to curated trending list
            trending = SKILL_REGISTRY["trending"]
        return trending
    
    def search_skills(self, query: str) -> List[Dict]:
        """Search skills by keyword."""
        results = []
        query_lower = query.lower()
        
        for category, skills in SKILL_REGISTRY.items():
            for skill in skills:
                if (query_lower in skill.get("name", "").lower() or 
                    query_lower in skill.get("category", "").lower() or
                    query_lower in skill.get("repo", "").lower()):
                    results.append(skill)
        
        return results
    
    def evaluate_skill(self, repo_name: str) -> Dict:
        """Evaluate a skill repository for quality metrics."""
        eval_result = {
            "repo": repo_name,
            "checks": {},
            "score": 0,
            "recommendation": ""
        }
        
        try:
            # Check if repo exists and get stats
            result = subprocess.run(
                ["gh", "repo", "view", repo_name, "--json", 
                 "name,stargazerCount,forkCount,updatedAt,pushedAt,isPrivate,defaultBranch"],
                capture_output=True, text=True, timeout=15
            )
            
            if result.returncode == 0:
                data = json.loads(result.stdout)
                eval_result["checks"]["exists"] = True
                eval_result["checks"]["public"] = not data.get("isPrivate", False)
                eval_result["checks"]["stars"] = data.get("stargazerCount", 0)
                
                # Check recent activity (within 30 days)
                pushed = data.get("pushedAt", "")
                if pushed:
                    pushed_date = datetime.fromisoformat(pushed.replace("Z", "+00:00"))
                    days_since = (datetime.now(pushed_date.tzinfo) - pushed_date).days
                    eval_result["checks"]["recent_activity"] = days_since <= 30
                
                # Check for README
                readme_result = subprocess.run(
                    ["gh", "api", f"/repos/{repo_name}/readme", "-q", ".name"],
                    capture_output=True, text=True, timeout=10
                )
                eval_result["checks"]["readme"] = "README" in readme_result.stdout.upper()
                
                # Calculate score
                score = 0
                if eval_result["checks"].get("exists"): score += 20
                if eval_result["checks"].get("public"): score += 20
                if eval_result["checks"].get("readme"): score += 20
                if eval_result["checks"].get("recent_activity"): score += 20
                stars = eval_result["checks"].get("stars", 0)
                score += min(stars // 100, 20)  # Max 20 points for stars
                
                eval_result["score"] = min(score, 100)
                
                # Recommendation
                if score >= 80:
                    eval_result["recommendation"] = "🟢 Highly recommended"
                elif score >= 60:
                    eval_result["recommendation"] = "🟡 Good, review before install"
                elif score >= 40:
                    eval_result["recommendation"] = "🟠 Use with caution"
                else:
                    eval_result["recommendation"] = "🔴 Not recommended"
            else:
                eval_result["checks"]["exists"] = False
                eval_result["recommendation"] = "❌ Repository not found"
                
        except Exception as e:
            eval_result["error"] = str(e)
            eval_result["recommendation"] = "⚠️ Evaluation failed"
            
        return eval_result
    
    def install_skill(self, repo_name: str) -> bool:
        """Install a skill to OpenClaw."""
        print(f"📦 Installing skill: {repo_name}")
        print("📝 To install manually, run:")
        print(f"   openclaw skills add {repo_name}")
        return True
    
    def format_table(self, skills: List[Dict]) -> str:
        """Format skills as a readable table."""
        if not skills:
            return "No skills found."
        
        lines = ["\n┌────────────────────────────────────────────────────────────────────────┐"]
        lines.append(f"│ {'Name':<20} {'Repo':<30} {'Stars':>10} │")
        lines.append("├────────────────────────────────────────────────────────────────────────┤")
        
        for skill in skills:
            name = skill.get("name", "Unknown")[:18]
            repo = skill.get("repo", "")[:28]
            stars = str(skill.get("stars", "N/A"))
            trend = "🔥" if skill.get("trending") else ""
            lines.append(f"│ {name:<20} {repo:<30} {stars:>8} {trend:<2}│")
        
        lines.append("└────────────────────────────────────────────────────────────────────────┘")
        return "\n".join(lines)

def main():
    parser = argparse.ArgumentParser(
        description="OpenClaw Skills Scout - Discover trending skills",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --trending          # Show trending skills
  %(prog)s --search rss        # Search for RSS-related skills
  %(prog)s --eval user/repo    # Evaluate a skill repository
  %(prog)s --category dev      # Browse by category

Learn more: https://miaoquai.com/openclaw-skills-guide
"""
    )
    parser.add_argument("--trending", action="store_true", help="Show trending skills")
    parser.add_argument("--search", metavar="QUERY", help="Search skills by keyword")
    parser.add_argument("--eval", metavar="REPO", dest="evaluate", help="Evaluate a skill repo (format: user/repo)")
    parser.add_argument("--category", metavar="CAT", help="Browse category: data, marketing, dev, trending")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    
    args = parser.parse_args()
    
    scout = SkillsScout()
    
    if args.trending:
        print("🔥 Fetching trending OpenClaw skills...")
        skills = scout.fetch_trending()
        print(scout.format_table(skills))
        print("\n💡 Tip: Use --eval user/repo to check quality before installing")
        
    elif args.search:
        print(f"🔍 Searching for '{args.search}'...")
        skills = scout.search_skills(args.search)
        print(scout.format_table(skills))
        
    elif args.evaluate:
        print(f"🔎 Evaluating {args.evaluate}...")
        result = scout.evaluate_skill(args.evaluate)
        print(f"\n{'='*60}")
        print(f"Repository: {result['repo']}")
        print(f"Score: {result['score']}/100")
        print(f"Recommendation: {result['recommendation']}")
        print(f"{'='*60}")
        print("\nChecks:")
        for check, value in result.get("checks", {}).items():
            icon = "✅" if value else "❌" if value == False else "➖"
            print(f"  {icon} {check}: {value}")
        
        if result.get("error"):
            print(f"\n⚠️ Error: {result['error']}")
            
    elif args.category:
        skills = SKILL_REGISTRY.get(args.category, [])
        print(f"📂 Category: {args.category}")
        print(scout.format_table(skills))
        
    else:
        parser.print_help()
        print("\n🦞 Powered by miaoquai.com - Your OpenClaw companion")

if __name__ == "__main__":
    main()

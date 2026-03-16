#!/usr/bin/env python3
"""
AI Content Repurposing Tool
Turn one content piece into multiple formats: tweets, LinkedIn posts, newsletters, video scripts
"""

import os
import json
from datetime import datetime

# Configuration
OUTPUT_DIR = "output"
PROMPTS = {
    "tweets": """Create 3-5 tweet-length hooks from this content. 
Each should be under 280 chars, engaging, with appropriate hashtags.
Content: {content}""",
    
    "linkedin": """Create a LinkedIn post from this content.
Professional tone, include a hook, body, and CTA.
Content: {content}""",
    
    "newsletter": """Create a newsletter summary from this content.
Conversational tone, 2-3 short paragraphs.
Content: {content}""",
    
    "video_script": """Create a 60-second video script from this content.
Hook (5s) + Value (45s) + CTA (10s).
Content: {content}"""
}

def get_api_key():
    """Get API key from environment or credentials file"""
    # Try environment first
    api_key = os.environ.get("OPENAI_API_KEY") or os.environ.get("ANTHROPIC_API_KEY")
    if api_key:
        return api_key
    
    # Try credentials file
    creds_path = os.path.expanduser("~/.openclaw/credentials.json")
    if os.path.exists(creds_path):
        with open(creds_path) as f:
            creds = json.load(f)
            return creds.get("openai_api_key") or creds.get("anthropic_api_key")
    
    return None

def generate_content(content, format_type, model="minimax"):
    """Generate repurposed content using available API"""
    # This is a placeholder - integrate with actual API
    prompt = PROMPTS.get(format_type, PROMPTS["tweets"]).format(content=content)
    
    # For now, return a structured response
    return {
        "format": format_type,
        "prompt": prompt,
        "content": f"[Generated {format_type} would go here]",
        "timestamp": datetime.now().isoformat()
    }

def repurpose(content, formats=None):
    """Main function to repurpose content"""
    if formats is None:
        formats = ["tweets", "linkedin", "newsletter", "video_script"]
    
    results = {}
    for fmt in formats:
        results[fmt] = generate_content(content, fmt)
    
    return results

def save_results(results, filename=None):
    """Save results to JSON file"""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    if filename is None:
        filename = f"repurposed_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    
    filepath = os.path.join(OUTPUT_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(results, f, indent=2)
    
    return filepath

# CLI
if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="AI Content Repurposing Tool")
    parser.add_argument("content", nargs="?", help="Content to repurpose")
    parser.add_argument("--formats", nargs="+", default=["tweets", "linkedin"],
                       help="Output formats: tweets, linkedin, newsletter, video_script")
    parser.add_argument("--output", "-o", help="Output filename")
    
    args = parser.parse_args()
    
    if args.content:
        results = repurpose(args.content, args.formats)
        filepath = save_results(results, args.output)
        print(f"✅ Saved to: {filepath}")
        print(json.dumps(results, indent=2))
    else:
        print(__doc__)
        print("\nExample usage:")
        print('  python content_repurpose.py "Your blog post content here" --formats tweets linkedin')

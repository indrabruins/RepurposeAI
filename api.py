#!/usr/bin/env python3
"""
RepurposeAI - Production Backend
FastAPI + OpenAI integration
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os

# OpenAI integration
try:
    from openai import OpenAI
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    client = None

app = FastAPI(title="RepurposeAI API", version="1.0.0")

# In-memory storage
repurposes_db = []

class RepurposeRequest(BaseModel):
    content: str
    formats: List[str]
    user_id: Optional[str] = "demo"

class RepurposeResponse(BaseModel):
    results: dict
    timestamp: str
    formats_completed: List[str]

@app.get("/")
def root():
    return {
        "name": "RepurposeAI API",
        "version": "1.0.0",
        "status": "operational",
        "openai_connected": OPENAI_AVAILABLE,
        "docs": "/docs"
    }

@app.get("/health")
def health():
    return {"status": "healthy", "openai": OPENAI_AVAILABLE}

@app.post("/api/repurpose", response_model=RepurposeResponse)
def repurpose_content(request: RepurposeRequest):
    """Repurpose content into multiple formats"""
    
    results = {}
    
    for fmt in request.formats:
        results[fmt] = generate_with_ai(request.content, fmt)
    
    from datetime import datetime
    response = RepurposeResponse(
        results=results,
        timestamp=datetime.now().isoformat(),
        formats_completed=request.formats
    )
    
    repurposes_db.append({
        "user_id": request.user_id,
        "request": request.dict(),
        "response": response.dict()
    })
    
    return response

def generate_with_ai(content: str, format_type: str) -> str:
    """Generate content using OpenAI or fallback to templates"""
    
    if OPENAI_AVAILABLE and client:
        try:
            prompts = {
                "tweets": f"Create 5 engaging tweets from this content. Keep under 280 chars each. Use emojis:\n\n{content}",
                "linkedin": f"Write a compelling LinkedIn post from this content. Professional tone, include a CTA:\n\n{content}",
                "newsletter": f"Write a weekly newsletter style piece from this content. Casual, friendly tone:\n\n{content}",
                "video_script": f"Write a 60-second video script. Include hook, value, CTA format:\n\n{content}"
            }
            
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompts.get(format_type, content)}],
                max_tokens=1000
            )
            return response.choices[0].message.content
        except Exception as e:
            print(f"OpenAI error: {e}")
    
    return generate_templates(content, format_type)

def generate_templates(content: str, format_type: str) -> str:
    """Fallback template-based generation"""
    templates = {
        "tweets": f"""🔥 Key takeaways:

1. First insight
2. Second key point  
3. Third important detail
4. Fourth takeaway
5. Fifth value point

Which resonates most? 👇

#ContentMarketing""",
        
        "linkedin": f"""Most creators make one mistake: create once, post once.

Your content has infinite potential. One blog → 10 tweets → 1 LinkedIn post → 1 newsletter.

Creators who 10x their reach repurpose strategically.

What's one piece of content you're sitting on? 👇

#ContentStrategy #Repurpose""",
        
        "newsletter": f"""Hey!

Here's what I want to share:

{content[:300]}...

Quality repurposing beats quantity.

Save this. Act on it.

—""",
        
        "video_script": f"""[HOOK]
You're wasting 80% of your content.

[VALUE]
Most creators post once and move on. That's mining gold and using one nugget.

The secret: repurpose for every platform.

[CTA]
Try it with your next content."""
    }
    return templates.get(format_type, content)

@app.get("/api/history/{user_id}")
def get_history(user_id: str):
    user_history = [r for r in repurposes_db if r["user_id"] == user_id]
    return {"history": user_history}

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)

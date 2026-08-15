def parse_quick_add(description: str) -> dict:
    desc_lower = description.lower()
    priority = "medium"
    
    # Priority चेक करना
    if "urgent" in desc_lower or "asap" in desc_lower:
        priority = "high"
    elif "whenever" in desc_lower or "low priority" in desc_lower:
        priority = "low"
        
    # Due date चेक करना
    due_date_hint = None
    date_phrases = ["today", "tomorrow", "next week", "next monday", "next tuesday", "next wednesday", "next thursday", "next friday", "next saturday", "next sunday"]
    bare_days = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
    
    matched_date = None
    for phrase in date_phrases:
        if phrase in desc_lower:
            due_date_hint = phrase
            matched_date = phrase
            break
            
    if not due_date_hint:
        for day in bare_days:
            if day in desc_lower:
                due_date_hint = day
                matched_date = day
                break

    # Title निकालना (Keywords हटाकर)
    title = description
    keywords = ["urgent", "asap", "whenever", "low priority"]
    for kw in keywords:
        start_idx = title.lower().find(kw)
        while start_idx != -1:
            title = title[:start_idx] + title[start_idx + len(kw):]
            start_idx = title.lower().find(kw)
            
    if matched_date:
        start_idx = title.lower().find(matched_date)
        while start_idx != -1:
            title = title[:start_idx] + title[start_idx + len(matched_date):]
            start_idx = title.lower().find(matched_date)
            
    title = title.strip()
    if not title:
        title = "Untitled task"
        
    return {"title": title, "priority": priority, "due_date_hint": due_date_hint}
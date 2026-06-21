import os
import re

# The new image URL
new_image = "https://images.unsplash.com/photo-1451187580459-43490279c0fa?w=500&q=80"

# Regex pattern for emojis
emoji_pattern = re.compile(
    r'['
    r'\U0001f600-\U0001f64f'  # emoticons
    r'\U0001f300-\U0001f5ff'  # symbols & pictographs
    r'\U0001f680-\U0001f6ff'  # transport & map symbols
    r'\U0001f1e0-\U0001f1ff'  # flags
    r'\U00002702-\U000027b0'
    r'\U000024c2-\U0001f251'
    r'\u2600-\u26ff'         # misc symbols
    r'\u2700-\u27bf'         # dingbats
    r']+',
    re.UNICODE)

def remove_emojis_and_update_image(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Replace the image
    content = content.replace("https://ui-avatars.com/api/?name=Shantanu+Jadhav&background=E94057&color=fff&size=512", new_image)
    
    # Remove emojis
    content = emoji_pattern.sub(r'', content)
    
    # Also remove some stray emojis that might not be caught by the general regex
    stray_emojis = ["⚠️", "✅", "❌", "📄", "📥", "ℹ️", "📍", "🗺️", "🚀", "🎯", "💡", "🔍", "📊", "💼", "📝", "📱", "🌐", "🧑‍💻", "👨‍💻", "👩‍💻", "🎓", "🏆", "🌟", "🔥", "✨"]
    for emoji in stray_emojis:
        content = content.replace(emoji, "")

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

# Process app.py
remove_emojis_and_update_image('app.py')

print("Updated image and removed emojis.")

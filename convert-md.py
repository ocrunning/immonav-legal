import re

def md_to_html(md_content, title):
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} - immonav</title>
  <style>
    * {{ margin: 0; padding: 0; box-sizing: border-box; }}
    body {{
      font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      line-height: 1.6;
      color: #333;
      background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
      min-height: 100vh;
      padding: 20px;
    }}
    .container {{
      max-width: 900px;
      margin: 0 auto;
      background: white;
      padding: 50px;
      border-radius: 12px;
      box-shadow: 0 10px 40px rgba(0,0,0,0.3);
    }}
    h1 {{ color: #10d5c2; margin-bottom: 10px; font-size: 2.2em; }}
    h2 {{ color: #1a1a2e; margin-top: 30px; margin-bottom: 15px; font-size: 1.5em; }}
    h3 {{ color: #333; margin-top: 20px; margin-bottom: 10px; font-size: 1.2em; }}
    p {{ margin-bottom: 15px; }}
    ul {{ margin-left: 30px; margin-bottom: 15px; }}
    li {{ margin-bottom: 8px; }}
    strong {{ color: #1a1a2e; }}
    .meta {{ color: #666; font-size: 0.9em; margin-bottom: 30px; }}
    .back {{ margin-bottom: 30px; }}
    .back a {{ color: #10d5c2; text-decoration: none; font-weight: 600; }}
    .back a:hover {{ text-decoration: underline; }}
    hr {{ border: none; border-top: 2px solid #eee; margin: 30px 0; }}
  </style>
</head>
<body>
  <div class="container">
    <div class="back"><a href="/">← Back to Home</a></div>
'''
    
    # Convert markdown to HTML
    lines = md_content.split('\n')
    in_list = False
    
    for line in lines:
        line = line.strip()
        
        if not line:
            if in_list:
                html += '</ul>\n'
                in_list = False
            html += '<p></p>\n'
            continue
            
        # Headers
        if line.startswith('# '):
            html += f'<h1>{line[2:]}</h1>\n'
        elif line.startswith('## '):
            html += f'<h2>{line[3:]}</h2>\n'
        elif line.startswith('### '):
            html += f'<h3>{line[4:]}</h3>\n'
        # Bold
        elif '**' in line:
            if line.startswith('**') and line.endswith('**'):
                html += f'<p><strong>{line[2:-2]}</strong></p>\n'
            else:
                line = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', line)
                html += f'<p>{line}</p>\n'
        # List items
        elif line.startswith('- '):
            if not in_list:
                html += '<ul>\n'
                in_list = True
            html += f'<li>{line[2:]}</li>\n'
        # Horizontal rule
        elif line == '---':
            if in_list:
                html += '</ul>\n'
                in_list = False
            html += '<hr>\n'
        # Regular paragraph
        else:
            if in_list:
                html += '</ul>\n'
                in_list = False
            html += f'<p>{line}</p>\n'
    
    if in_list:
        html += '</ul>\n'
    
    html += '''  </div>
</body>
</html>'''
    
    return html

# Convert ToS
with open('terms-of-service.md', 'r') as f:
    tos_md = f.read()
tos_html = md_to_html(tos_md, 'Terms of Service')
with open('public/terms.html', 'w') as f:
    f.write(tos_html)

# Convert Privacy
with open('privacy-policy.md', 'r') as f:
    privacy_md = f.read()
privacy_html = md_to_html(privacy_md, 'Privacy Policy')
with open('public/privacy.html', 'w') as f:
    f.write(privacy_html)

print("✅ Converted ToS and Privacy to HTML")

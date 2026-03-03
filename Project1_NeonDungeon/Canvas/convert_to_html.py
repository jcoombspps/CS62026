import os
import re

# Setup paths
CANVAS_DIR = "/Users/jcoombs/Documents/CS62026/Project1_NeonDungeon/Canvas"

def simple_md_to_html(md_text):
    # Strip the Mission title if it exists to replace with the styled header
    # e.g., # Lesson Overview Template: Lesson 1 The Explorer
    title_match = re.search(r'^# (.*)$', md_text, flags=re.M)
    if title_match:
        title = title_match.group(1)
        md_text = md_text.replace(title_match.group(0), "")
    else:
        title = "Lesson Overview"

    # Pre-process bold
    md_text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', md_text)
    
    # Links
    md_text = re.sub(r'\[(.*?)\]\((.*?)\)', r'<a href="\2">\1</a>', md_text)

    # Specific Section Replacements
    sections = []
    
    # Header
    header = f'<p><span style="background-color: #bfedd2;"><strong>{title}&nbsp;</strong></span></p>\n<hr />'
    
    # Objective
    obj_match = re.search(r'<strong>Objective</strong>: (.*)', md_text)
    if obj_match:
        obj_text = obj_match.group(1).strip()
        objective = f'<p><span style="background-color: #eccafa;"><strong><span style="font-size: 10pt; background-color: #eccafa;">Objective:&nbsp; &nbsp;</span></strong></span><span style="font-family: inherit; font-size: 1rem;">{obj_text}</span></p>'
        md_text = md_text.replace(obj_match.group(0), "")
    else:
        objective = ""

    # Success Criteria
    succ_match = re.search(r'<strong>Students will be successful when</strong>:\n\n((?:- \[ \].*\n?)+)', md_text)
    if succ_match:
        items = re.findall(r'- \[ \] (.*)', succ_match.group(1))
        div_items = "".join([f'    <div><span>[ ] {item}</span></div>\n' for item in items])
        success = f'<p><span style="background-color: #c2e0f4;"><strong><span style="font-size: 10pt; background-color: #c2e0f4;">Students will be successful when:</span></strong></span></p>\n<div>\n{div_items}</div>'
        md_text = md_text.replace(succ_match.group(0), "")
    else:
        success = ""

    # Build Top Part
    top_part = f"{header}\n{objective}\n{success}\n<p>&nbsp;</p>\n<hr />\n<p>&nbsp;</p>"

    # Process remaining content
    remaining = md_text.strip()
    
    # Mission Steps heading
    remaining = re.sub(r'^## (🛠️ Mission Steps)$', r'<h2>\1</h2>', remaining, flags=re.M)
    # Subheadings
    remaining = re.sub(r'^### (.*)$', r'<h3>\1</h3>', remaining, flags=re.M)
    
    # Flavor heading
    remaining = re.sub(r'^## (🎨 Customize Your Flavor)$', r'<h2>\1</h2>', remaining, flags=re.M)
    # Help heading
    remaining = re.sub(r'^## (📚 Help & Research \(Unity 6\))$', r'<h2>\1</h2>', remaining, flags=re.M)

    # General replacements for clean paragraphs and lists
    lines = remaining.split('\n')
    processed_lines = []
    in_list = False
    
    for line in lines:
        stripped = line.strip()
        
        # Section dividers (Replace standard MD ones or inject before headers)
        if stripped == '---':
            processed_lines.append('<hr />')
            continue

        # Inject HR before major headers if not already there
        if stripped.startswith('<h2>'):
            if processed_lines and processed_lines[-1] != '<hr />':
                processed_lines.append('<p>&nbsp;</p>')
                processed_lines.append('<hr />')
                processed_lines.append('<p>&nbsp;</p>')

        # List items
        if stripped.startswith('- ') or stripped.startswith('* '):
            if not in_list:
                processed_lines.append('<ul>')
                in_list = True
            content = stripped[2:]
            # Handle inline code in lists
            content = content.replace('`', '<code>', 1).replace('`', '</code>', 1)
            processed_lines.append(f'    <li>{content}</li>')
            continue
        elif in_list and stripped:
            pass
        elif in_list:
            processed_lines.append('</ul>')
            in_list = False
            
        # Paragraphs and Spacing
        if not stripped:
            processed_lines.append('<p>&nbsp;</p>')
        elif stripped == '&nbsp;':
            processed_lines.append('<p>&nbsp;</p>')
        elif stripped.startswith('<div class="alert'):
            processed_lines.append(line)
        elif not stripped.startswith('<'):
            line = line.replace('`', '<code>', 1).replace('`', '</code>', 1)
            processed_lines.append(f'<p>{line}</p>')
        else:
            processed_lines.append(line)
            
    if in_list:
        processed_lines.append('</ul>')

    final_body = f"{top_part}\n" + "\n".join(processed_lines)
    
    # Add trailing HR if needed for aesthetic
    if not final_body.strip().endswith('<hr />'):
        final_body += "\n<p>&nbsp;</p>\n<hr />\n<p>&nbsp;</p>"

    return final_body

def convert_all():
    # Keep simple style for the local preview, but the generated HTML will work in Canvas
    style = """
    <style>
        body { font-family: sans-serif; line-height: 1.6; max-width: 800px; margin: auto; padding: 2em; color: #333; }
        h2 { margin-top: 1em; }
        .alert { padding: 15px; margin-bottom: 20px; border: 1px solid #bce8f1; border-radius: 4px; background-color: #d9edf7; color: #31708f; }
    </style>
    """
    
    for filename in os.listdir(CANVAS_DIR):
        if filename.endswith(".md"):
            with open(os.path.join(CANVAS_DIR, filename), 'r') as f:
                content = f.read()
            
            html_body = simple_md_to_html(content)
            full_html = f"<html><head>{style}</head><body>{html_body}</body></html>"
            
            out_name = filename.replace(".md", ".html")
            with open(os.path.join(CANVAS_DIR, out_name), 'w') as f:
                f.write(full_html)
            print(f"Generated {out_name}")

if __name__ == "__main__":
    convert_all()

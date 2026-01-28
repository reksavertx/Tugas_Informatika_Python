# Keyword Argument List / Kwargs (**)

def tag_html(tag,text,**atributes):
    html = f"<{tag}"

    for key,value in atributes.items():
        html += f" {key}='{value}'"
    
    html += f">{text}</{tag}>"
    return html

print(tag_html("p","manusia"))

print(tag_html("a","ethjkt",href="ethjkt.com"))
from flask import Flask, request, jsonify, render_template_string

app = Flask(__name__)

notes = []

# 🏠 Home + UI
@app.route('/')
def home():
    return render_template_string("""
    <html>
    <head>
        <title>Notes App</title>
    </head>
    <body>
        <h2>Simple Notes App 📝</h2>

        <form action="/add" method="get">
            <input type="text" name="text" placeholder="Enter note" required>
            <button type="submit">Add Note</button>
        </form>

        <br>

        <a href="/notes">View Notes</a>
    </body>
    </html>
    """)

# ➕ Add note
@app.route('/add')
def add_note():
    text = request.args.get('text')
    notes.append({"note": text})
    return f"""
    <h3>Added: {text} ✅</h3>
    <a href="/">Go Back</a>
    """

# 📖 View notes
@app.route('/notes')
def get_notes():
    output = "<h2>All Notes 📋</h2>"
    for i, note in enumerate(notes):
        output += f"<p>{i}: {note['note']} <a href='/delete/{i}'>❌ Delete</a></p>"
    output += "<br><a href='/'>Go Back</a>"
    return output

# ❌ Delete note
@app.route('/delete/<int:index>')
def delete_note(index):
    if index < len(notes):
        notes.pop(index)
    return """
    <h3>Deleted ✅</h3>
    <a href="/notes">Back to Notes</a>
    """

if __name__ == '__main__':
    app.run(debug=True)
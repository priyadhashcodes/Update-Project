from flask import Flask, request, redirect, render_template

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            # ✅ Save the file
            file.save(f"/home/username/uploads/{file.filename}")  # Update path as needed

            # ✅ After successful upload, redirect to next URL
            return redirect("https://dms-staging.ripplr.in")

    return '''
        <form method="POST" enctype="multipart/form-data">
            <input type="file" name="file" required>
            <button type="submit">Upload</button>
        </form>
    '''


if __name__ == '__main__':
    app.run()

import os
from backend import create_app

app = create_app()

if __name__ == '__main__':
    # Cloud Run provides the port via the PORT environment variable.
    # Default to 8080 for local testing to match Cloud Run's default.
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port, debug=False)

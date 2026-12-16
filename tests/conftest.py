from backend.app.database import initialize_database

# The application creates its SQLite schema on startup. Tests need the
# same schema and synthetic fixtures before individual test modules load.
initialize_database()

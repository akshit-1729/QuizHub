from config.config import get_config  # Import the get_config function

def get_db_uri():
    # Get database configuration from 'Quiz_App_DB' section
    Quiz_App_DB = get_config('Quiz_App_DB')
    
    # Unpack database configuration values
    host, database, user, password, port = Quiz_App_DB.values()
    
    # Formulate and return the database URI
    return f'postgresql://{user}:{password}@{host}:{port}/{database}'

def get_secret_key():
    # Get secret key from 'SECRET_KEY' section
    SECRET_KEY = get_config('SECRET_KEY')
    
    # Retrieve the 'key' value from the configuration
    key = SECRET_KEY['key']
    
    # Return the secret key
    return key

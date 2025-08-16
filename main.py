from website import create_app  # Import create_app function from the website module

app = create_app()  # Create the Flask application using the create_app function

if __name__ == '__main__':
    app.run(debug=True)  # Run the application in debug mode if executed as the main module

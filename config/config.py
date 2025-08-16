from configparser import ConfigParser  # Import necessary module

filename = './config/config_details.ini'  # Specify the configuration file path

def get_config(section):
    parser = ConfigParser()  # Create a ConfigParser instance
    
    parser.read(filename)  # Read the configuration file
    
    data = {}  # Initialize an empty dictionary
    
    if parser.has_section(section):  # Check if the specified section exists
        params = parser.items(section)  # Retrieve parameters for the section
        
        for param in params:
            data[param[0]] = param[1]  # Populate the dictionary with key-value pairs
    
    return data  # Return the populated dictionary

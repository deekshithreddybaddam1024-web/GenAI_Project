import google.generativeai as genai

# Configure the API key
GOOGLE_API_KEY ='AIzaSyD8HyaP88M4WyugcsSOLgbXK7WDYNPgd6g'
genai.configure(api_key=GOOGLE_API_KEY)

# Initialize the Gemini Pro model with a supported model
model = genai.GenerativeModel('gemini-pro-latest')

# Generate content with a specific prompt
prompt ="how many colors in rainbow"

generation_config =genai.GenerationConfig(temperature=1)
response =model.generate_content(prompt, generation_config=generation_config)

# Print the response
print(response.text)
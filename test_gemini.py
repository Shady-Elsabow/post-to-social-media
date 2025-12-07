import gemini_module 

gemini = gemini_module.Gemini()

response = gemini.chat(
    prompt="What text do you see in this image?",
    images=["hello_world.jpg"]
)

print(response)

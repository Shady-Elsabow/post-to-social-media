from openRouter_module import OpenRouter
import base64

router = OpenRouter()

with open("hello_world.jpg", "rb") as f:
    image_data = base64.b64encode(f.read()).decode("utf-8")

messages = [{
    "role": "user",
    "content": [
        {"type": "text", "text": "What text do you see in this image?"},
        {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_data}"}}
    ]
}]

response = router.chat("amazon/nova-2-lite-v1:free", messages)

if 'choices' in response:
    print(response['choices'][0]['message']['content'])
else:
    print(response)

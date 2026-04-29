#!/usr/bin/env python3
import sys
import json
import requests
import re

def main():
    if len(sys.argv) < 2:
        print("Usage: python illustration_generator.py \"article_content\"")
        sys.exit(1)

    article_content = sys.argv[1]
    api_key = "sk-YEMMxeGLHf9MzbadYv0mOnZXNuSEx28OFx6DGDTy1G2JorwN"
    model = "gemini-3-pro-image-preview"
    style = "手绘漫画风格，温暖、亲和、有故事感，横向或方形构图，画面干净，主体清晰"

    def generate_image(prompt):
        url = "https://api.apimart.ai/v1/images/generations"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": model,
            "prompt": prompt,
            "response_format": "url"
        }
        try:
            response = requests.post(url, headers=headers, json=data)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error generating image: {e}")
            return None

    def split_article(content):
        words = re.findall(r'\w+', content)
        total = len(words)
        part1 = words[:int(total*0.3)]
        part2 = words[int(total*0.3):int(total*0.6)]
        part3 = words[int(total*0.6):]
        return [' '.join(part1), ' '.join(part2), ' '.join(part3)]

    parts = split_article(article_content)
    prompts = [
        f"{style} - {parts[0]}",
        f"{style} - {parts[1]}",
        f"{style} - {parts[2]}"
    ]

    images = []
    for prompt in prompts:
        result = generate_image(prompt)
        if result:
            images.append(result)

    print(json.dumps({"images": images}))

if __name__ == "__main__":
    main()
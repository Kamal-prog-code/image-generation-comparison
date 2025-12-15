"""
Image Generation Comparison Tool
Generates images using multiple open-source and free AI services
"""

import requests
import os
import time
from io import BytesIO
from PIL import Image
from datetime import datetime
import json
from typing import Dict, List, Optional, Tuple


class ImageGeneratorBase:
    """Base class for image generators"""

    def __init__(self, name: str):
        self.name = name
        self.output_dir = "generated_images"
        os.makedirs(self.output_dir, exist_ok=True)

    def generate(self, prompt: str, **kwargs) -> Optional[str]:
        """Generate image and return filepath"""
        raise NotImplementedError

    def save_image(self, image: Image.Image, prompt: str, suffix: str = "") -> str:
        """Save image to file"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        safe_prompt = "".join(c for c in prompt[:30] if c.isalnum() or c in (' ', '_')).rstrip()
        safe_prompt = safe_prompt.replace(' ', '_')
        filename = f"{self.name}_{safe_prompt}_{timestamp}{suffix}.png"
        filepath = os.path.join(self.output_dir, filename)
        image.save(filepath)
        return filepath


class PollinationsAI(ImageGeneratorBase):
    """Pollinations.AI - Free, no API key required"""

    def __init__(self):
        super().__init__("pollinations")
        self.base_url = "https://image.pollinations.ai/prompt"

    def generate(self, prompt: str, width: int = 1024, height: int = 1024, **kwargs) -> Optional[str]:
        """Generate image using Pollinations.AI"""
        try:
            print(f"[{self.name}] Generating image for: {prompt}")

            # Pollinations.AI URL structure
            url = f"{self.base_url}/{requests.utils.quote(prompt)}?width={width}&height={height}&nologo=true"

            response = requests.get(url, timeout=60)
            response.raise_for_status()

            image = Image.open(BytesIO(response.content))
            filepath = self.save_image(image, prompt)

            print(f"[{self.name}] ✓ Image saved to {filepath}")
            return filepath

        except Exception as e:
            print(f"[{self.name}] ✗ Error: {str(e)}")
            return None


class StableDiffusionWeb(ImageGeneratorBase):
    """Stable Diffusion via web API"""

    def __init__(self):
        super().__init__("stable_diffusion")
        # Using a public Stable Diffusion endpoint
        self.base_url = "https://stablediffusionapi.com/api/v3/text2img"

    def generate(self, prompt: str, **kwargs) -> Optional[str]:
        """Generate image using Stable Diffusion API"""
        try:
            print(f"[{self.name}] Generating image for: {prompt}")

            # Note: This is a demo endpoint - in production, you'd use your own API key
            payload = {
                "key": "demo",  # This would be replaced with actual API key
                "prompt": prompt,
                "negative_prompt": "blurry, bad quality, distorted",
                "width": "512",
                "height": "512",
                "samples": "1",
                "num_inference_steps": "20",
                "seed": None,
                "guidance_scale": 7.5,
                "safety_checker": "yes",
                "multi_lingual": "no",
                "panorama": "no",
                "self_attention": "no",
                "upscale": "no",
                "webhook": None,
                "track_id": None
            }

            # For demo purposes, we'll simulate this
            # In a real scenario, you'd make the actual API call
            print(f"[{self.name}] Note: Using alternative method due to API limitations")
            return None

        except Exception as e:
            print(f"[{self.name}] ✗ Error: {str(e)}")
            return None


class HuggingFaceInference(ImageGeneratorBase):
    """Hugging Face Inference API"""

    def __init__(self):
        super().__init__("huggingface")
        self.api_url = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-2-1"

    def generate(self, prompt: str, **kwargs) -> Optional[str]:
        """Generate image using Hugging Face Inference API"""
        try:
            print(f"[{self.name}] Generating image for: {prompt}")

            # Note: This requires a Hugging Face API token
            # For demo, we'll note this limitation
            headers = {"Authorization": "Bearer YOUR_HF_TOKEN"}

            payload = {"inputs": prompt}

            # For demo purposes, we'll skip the actual API call
            print(f"[{self.name}] Note: Requires API token - skipping for demo")
            return None

        except Exception as e:
            print(f"[{self.name}] ✗ Error: {str(e)}")
            return None


class DeepAIGenerator(ImageGeneratorBase):
    """DeepAI Image Generator"""

    def __init__(self):
        super().__init__("deepai")
        self.api_url = "https://api.deepai.org/api/text2img"

    def generate(self, prompt: str, **kwargs) -> Optional[str]:
        """Generate image using DeepAI API"""
        try:
            print(f"[{self.name}] Generating image for: {prompt}")

            # DeepAI requires API key
            # For demo purposes, we'll note this limitation
            headers = {'api-key': 'YOUR_DEEPAI_KEY'}
            data = {'text': prompt}

            print(f"[{self.name}] Note: Requires API key - skipping for demo")
            return None

        except Exception as e:
            print(f"[{self.name}] ✗ Error: {str(e)}")
            return None


class ImageGenStudio(ImageGeneratorBase):
    """Free Image Generation Service"""

    def __init__(self):
        super().__init__("imagegen")
        self.base_url = "https://api.craiyon.com/v3"

    def generate(self, prompt: str, **kwargs) -> Optional[str]:
        """Generate image using free service"""
        try:
            print(f"[{self.name}] Generating image for: {prompt}")

            # Craiyon (formerly DALL-E Mini) API
            payload = {
                "prompt": prompt,
                "model": "none",
                "negative_prompt": "",
                "token": None
            }

            # Note: API might have rate limits
            response = requests.post(self.base_url, json=payload, timeout=120)

            if response.status_code == 200:
                data = response.json()
                if 'images' in data and len(data['images']) > 0:
                    # Images are base64 encoded
                    import base64
                    img_data = base64.b64decode(data['images'][0])
                    image = Image.open(BytesIO(img_data))
                    filepath = self.save_image(image, prompt)
                    print(f"[{self.name}] ✓ Image saved to {filepath}")
                    return filepath

            print(f"[{self.name}] Note: Service returned status {response.status_code}")
            return None

        except Exception as e:
            print(f"[{self.name}] ✗ Error: {str(e)}")
            return None


class ImageGenerationComparison:
    """Main comparison class that orchestrates multiple generators"""

    def __init__(self):
        self.generators = [
            PollinationsAI(),
            # ImageGenStudio(),  # Can be slow, enable if needed
            # Add more generators as needed
        ]
        self.results = []

    def add_generator(self, generator: ImageGeneratorBase):
        """Add a custom generator"""
        self.generators.append(generator)

    def generate_all(self, prompts: List[str], **kwargs) -> Dict:
        """Generate images from all services for given prompts"""
        results = {
            "timestamp": datetime.now().isoformat(),
            "prompts": [],
        }

        for prompt in prompts:
            print(f"\n{'='*60}")
            print(f"Processing prompt: {prompt}")
            print(f"{'='*60}\n")

            prompt_results = {
                "prompt": prompt,
                "images": {}
            }

            for generator in self.generators:
                time.sleep(1)  # Rate limiting
                filepath = generator.generate(prompt, **kwargs)
                prompt_results["images"][generator.name] = filepath

            results["prompts"].append(prompt_results)
            self.results.append(prompt_results)

        # Save results metadata
        self.save_results(results)
        return results

    def save_results(self, results: Dict):
        """Save results metadata to JSON"""
        os.makedirs("results", exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filepath = f"results/generation_results_{timestamp}.json"

        with open(filepath, 'w') as f:
            json.dump(results, f, indent=2)

        print(f"\n✓ Results saved to {filepath}")


def main():
    """Main execution function"""
    print("=" * 60)
    print("Image Generation Comparison Tool")
    print("=" * 60)

    # Initialize comparison tool
    comparison = ImageGenerationComparison()

    # Define test prompts
    prompts = [
        "A serene mountain landscape at sunset with a crystal clear lake",
        "A futuristic cyberpunk city with neon lights and flying cars",
        "A cute robot playing with a kitten in a garden",
        "An astronaut riding a horse on Mars",
        "A magical forest with glowing mushrooms and fairy lights"
    ]

    print(f"\nWill generate {len(prompts)} images using {len(comparison.generators)} service(s)\n")

    # Generate images
    results = comparison.generate_all(prompts)

    print("\n" + "=" * 60)
    print("Generation Complete!")
    print("=" * 60)
    print(f"Check the 'generated_images' directory for results")
    print(f"Check the 'results' directory for metadata")


if __name__ == "__main__":
    main()

"""
Configuration Example for Image Generation Comparison Tool

Copy this file to config.py and customize for your needs
"""

# API Keys (get from respective services)
API_KEYS = {
    'huggingface': 'hf_...',  # Get from https://huggingface.co/settings/tokens
    'deepai': 'quickstart-...',  # Get from https://deepai.org/
    'replicate': 'r8_...',  # Get from https://replicate.com/account
}

# Default Image Generation Settings
IMAGE_SETTINGS = {
    'width': 1024,
    'height': 1024,
    'quality': 'high',  # 'low', 'medium', 'high'
}

# Service Configuration
ENABLED_SERVICES = [
    'pollinations',  # Always free, no API key needed
    # 'huggingface',  # Uncomment when you have API key
    # 'deepai',  # Uncomment when you have API key
]

# Rate Limiting (seconds between requests)
RATE_LIMITS = {
    'pollinations': 1,
    'huggingface': 2,
    'deepai': 3,
    'default': 1,
}

# Timeout Settings (seconds)
TIMEOUTS = {
    'generation': 120,  # Max time to wait for image generation
    'download': 60,  # Max time to wait for image download
}

# Output Directories
DIRECTORIES = {
    'images': 'generated_images',
    'results': 'results',
    'comparisons': 'comparisons',
}

# Default Prompts for Testing
DEFAULT_PROMPTS = [
    "A serene mountain landscape at sunset with a crystal clear lake",
    "A futuristic cyberpunk city with neon lights and flying cars",
    "A cute robot playing with a kitten in a garden",
]

# Negative Prompts (things to avoid in generation)
NEGATIVE_PROMPTS = {
    'default': "blurry, bad quality, distorted, ugly, duplicate",
    'photorealistic': "cartoon, painting, illustration, drawing",
    'artistic': "photograph, realistic, hyperrealistic",
}

# Comparison Settings
COMPARISON_SETTINGS = {
    'dpi': 150,  # Resolution for comparison images
    'figsize_per_image': 5,  # Size in inches for each image in comparison
    'grid_spacing': 0.3,  # Spacing between images in grid
}

# Prompt Templates
PROMPT_TEMPLATES = {
    'photorealistic': "{subject}, highly detailed, 8k, photorealistic, professional photography",
    'artistic': "{subject}, oil painting, artistic, detailed brushstrokes",
    'scifi': "{subject}, science fiction, futuristic, detailed, concept art",
    'fantasy': "{subject}, fantasy art, magical, ethereal, highly detailed",
    'minimal': "{subject}, minimalist, clean, simple, modern design",
}


def get_api_key(service: str) -> str:
    """Get API key for a service"""
    return API_KEYS.get(service, '')


def is_service_enabled(service: str) -> bool:
    """Check if a service is enabled"""
    return service in ENABLED_SERVICES


def get_rate_limit(service: str) -> float:
    """Get rate limit for a service"""
    return RATE_LIMITS.get(service, RATE_LIMITS['default'])


def apply_template(template_name: str, subject: str) -> str:
    """Apply a prompt template"""
    if template_name in PROMPT_TEMPLATES:
        return PROMPT_TEMPLATES[template_name].format(subject=subject)
    return subject


# Example usage
if __name__ == "__main__":
    print("Configuration Example")
    print("-" * 50)
    print(f"Enabled services: {ENABLED_SERVICES}")
    print(f"Image settings: {IMAGE_SETTINGS}")
    print(f"\nExample prompt with template:")
    print(apply_template('photorealistic', 'a mountain landscape'))

# Image Generation Comparison Tool

A comprehensive tool for comparing AI image generation across multiple open-source and free services.

## Overview

This project generates images using various AI services and creates detailed comparisons to help evaluate quality, style, and performance across different platforms.

## Features

- **Multiple AI Services**: Integrates with various free and open-source image generation APIs
- **Batch Generation**: Generate multiple images from a list of prompts
- **Visual Comparison**: Side-by-side comparison grids
- **Detailed Reports**: Text-based analysis and statistics
- **Master Overview**: Comprehensive view of all prompts across all services

## Supported Services

### Currently Active
- **Pollinations.AI**: Free, no API key required
  - High quality generations
  - Fast response times
  - No rate limiting for reasonable use

### Available (Requires API Keys)
- **Hugging Face Inference API**: Free tier available
- **Stable Diffusion API**: Various endpoints
- **DeepAI**: Free tier available
- **Craiyon** (DALL-E Mini): Free service

## Installation

```bash
# Install dependencies
pip install -r requirements.txt
```

## Quick Start

### Run Complete Comparison
```bash
python run_comparison.py
```

This will:
1. Generate images using all configured services
2. Create comparison visualizations
3. Generate detailed reports

### Generate Images Only
```bash
python image_generator.py
```

### Compare Existing Images
```bash
python image_comparison.py
```

## Usage

### Basic Example

```python
from image_generator import ImageGenerationComparison

# Initialize
comparison = ImageGenerationComparison()

# Define prompts
prompts = [
    "A serene mountain landscape at sunset",
    "A futuristic cyberpunk city"
]

# Generate images
results = comparison.generate_all(prompts)
```

### Custom Generators

```python
from image_generator import ImageGeneratorBase, ImageGenerationComparison

class MyCustomGenerator(ImageGeneratorBase):
    def __init__(self):
        super().__init__("custom")

    def generate(self, prompt: str, **kwargs):
        # Your implementation
        pass

# Add to comparison
comparison = ImageGenerationComparison()
comparison.add_generator(MyCustomGenerator())
```

### Comparison and Analysis

```python
from image_comparison import ImageComparator

# Load results
comparator = ImageComparator()
comparator.load_latest_results()

# Generate report
comparator.generate_report()

# Create visual comparisons
comparator.create_all_comparisons()
comparator.create_master_comparison()
```

## Project Structure

```
.
├── image_generator.py      # Core image generation module
├── image_comparison.py     # Comparison and analysis module
├── run_comparison.py       # Main execution script
├── requirements.txt        # Python dependencies
├── generated_images/       # Generated images (created at runtime)
├── results/               # JSON results and text reports
└── comparisons/           # Visual comparison images
```

## Output Files

### Generated Images
- Location: `./generated_images/`
- Format: PNG files
- Naming: `{service}_{prompt}_{timestamp}.png`

### Results Metadata
- Location: `./results/`
- Format: JSON files with generation metadata
- Text reports with detailed statistics

### Comparison Visualizations
- Location: `./comparisons/`
- Individual prompt comparisons
- Master comparison grid
- High-resolution PNG files (150 DPI)

## Configuration

### Adding API Keys

Edit the respective generator classes in `image_generator.py`:

```python
class HuggingFaceInference(ImageGeneratorBase):
    def __init__(self):
        super().__init__("huggingface")
        self.api_token = "YOUR_HF_TOKEN_HERE"
```

### Customizing Prompts

Edit the prompts list in `run_comparison.py` or `image_generator.py`:

```python
prompts = [
    "Your custom prompt 1",
    "Your custom prompt 2",
    # Add more...
]
```

### Image Parameters

Customize generation parameters:

```python
comparison.generate_all(
    prompts,
    width=1024,
    height=1024,
    # Add service-specific parameters
)
```

## Technical Details

### Image Generation Flow

1. **Initialize generators** - Each service has its own generator class
2. **Process prompts** - Iterate through prompts sequentially
3. **Generate images** - Call each service's API
4. **Save results** - Store images and metadata
5. **Handle errors** - Graceful fallback for failed generations

### Comparison Analysis

1. **Load results** - Read generation metadata
2. **Process images** - Load and validate image files
3. **Create grids** - Build visual comparison layouts
4. **Generate reports** - Compile statistics and insights
5. **Export visualizations** - Save high-quality comparison images

### Error Handling

- Network timeouts: 60-120 seconds per request
- Failed generations: Logged but don't stop execution
- Missing images: Displayed as "Not Generated" in comparisons
- Rate limiting: 1-second delay between requests

## Performance

- **Generation Time**: 5-30 seconds per image (varies by service)
- **Memory Usage**: ~500MB for typical batch
- **Disk Space**: ~2-5MB per generated image

## Limitations

- Some services require API keys (free tiers available)
- Rate limits vary by service
- Generation quality depends on the service
- Internet connection required

## Troubleshooting

### "No results to compare"
Run `python image_generator.py` first to generate images.

### "API key required"
Some services need API keys. Check the service's website for free tier access.

### "Connection timeout"
Increase timeout values in the generator classes or check your internet connection.

### Images not displaying
Check that PIL/Pillow is correctly installed: `pip install --upgrade Pillow`

## Extending the Tool

### Add New Service

1. Create a new generator class inheriting from `ImageGeneratorBase`
2. Implement the `generate()` method
3. Add to `ImageGenerationComparison` in the `__init__` method

```python
class NewService(ImageGeneratorBase):
    def __init__(self):
        super().__init__("newservice")

    def generate(self, prompt: str, **kwargs):
        # Implementation
        pass
```

### Custom Analysis

Extend `ImageComparator` with additional analysis methods:

```python
class CustomComparator(ImageComparator):
    def custom_analysis(self):
        # Your analysis code
        pass
```

## License

This project is open source and available for educational and commercial use.

## Contributing

Contributions are welcome! Areas for improvement:
- Additional image generation services
- Advanced comparison metrics (quality scoring, similarity analysis)
- Web interface
- Batch processing optimizations
- More visualization options

## Acknowledgments

- **Pollinations.AI** for free, high-quality image generation
- **Hugging Face** for democratizing AI access
- **Stable Diffusion** community for open-source models
- All open-source image generation projects

## Resources

- [Pollinations.AI Documentation](https://pollinations.ai/)
- [Hugging Face Inference API](https://huggingface.co/inference-api)
- [Stable Diffusion](https://stability.ai/)

---

**Note**: This tool is for comparison and educational purposes. Please respect each service's terms of use and rate limits.

# Quick Start Guide

Get started with the Image Generation Comparison Tool in minutes!

## Installation

```bash
# Clone the repository
git clone <repository-url>
cd Task

# Install dependencies
pip install -r requirements.txt
```

## Run Your First Comparison

```bash
python run_comparison.py
```

This single command will:
1. Generate 5 test images using Pollinations.AI
2. Create side-by-side comparisons
3. Generate detailed reports

## View Results

After running, check these directories:

```bash
# View generated images
ls generated_images/

# View comparison visualizations
ls comparisons/

# Read text report
cat results/comparison_report_*.txt
```

## Generate Custom Images

Create a file `my_prompts.txt`:
```
A sunset over the ocean
A futuristic city
A cute animal
```

Then run:

```bash
python image_generator.py
```

## Customize Prompts

Edit `run_comparison.py` and modify the prompts list:

```python
prompts = [
    "Your custom prompt here",
    "Another prompt",
    "Add as many as you want"
]
```

## Add More Services

To use additional image generation services:

1. Get API keys from:
   - [Hugging Face](https://huggingface.co/settings/tokens) (free)
   - [DeepAI](https://deepai.org/machine-learning-model/text2img) (free tier)

2. Edit `image_generator.py` and add your API keys

3. Uncomment the desired generators in the `ImageGenerationComparison.__init__()` method

## Understanding Output

### Generated Images
- **Location**: `generated_images/`
- **Format**: `{service}_{prompt}_{timestamp}.png`
- **Size**: Typically 512x512 or 1024x1024 pixels

### Comparison Grids
- **Location**: `comparisons/`
- **Individual**: One grid per prompt showing all services
- **Master**: Combined view of all prompts and services

### Reports
- **Location**: `results/`
- **JSON**: Machine-readable generation metadata
- **TXT**: Human-readable comparison report

## Common Tasks

### Generate More Images
```bash
python image_generator.py
```

### Compare Existing Images
```bash
python image_comparison.py
```

### View Latest Report
```bash
cat results/comparison_report_*.txt | tail -n 50
```

### Clean Up Generated Files
```bash
rm -rf generated_images/* results/* comparisons/*
```

## Troubleshooting

### No images generated
- Check internet connection
- Verify service is not rate-limited
- Try again in a few minutes

### Import errors
```bash
pip install -r requirements.txt --upgrade
```

### Low quality images
- Try different prompts with more detail
- Add negative prompts in the code
- Use higher resolution settings

## Tips for Best Results

1. **Be Specific**: "A red sports car on a mountain road at sunset" works better than "a car"

2. **Use Descriptive Language**: Include details about lighting, style, mood, and composition

3. **Avoid Negations**: Instead of "no blur", use "sharp and clear"

4. **Experiment**: Try different phrasings of the same concept

5. **Batch Processing**: Generate multiple variations by adding similar prompts

## Example Prompts That Work Well

```python
prompts = [
    "A photorealistic portrait of a wise old wizard with a long white beard",
    "An isometric view of a cozy coffee shop interior, pixel art style",
    "A majestic lion standing on a cliff overlooking the savanna at golden hour",
    "A steampunk airship floating above Victorian London, detailed illustration",
    "A minimalist logo design of a mountain peak, flat design, navy blue",
]
```

## Next Steps

- Read the full [README.md](README.md) for advanced features
- Explore the code in `image_generator.py` to understand the architecture
- Add your own custom generator classes
- Integrate with your own projects

## Support

For issues or questions:
- Check the [README.md](README.md) troubleshooting section
- Review the code comments
- Test with simple prompts first

---

**Ready to go?** Run `python run_comparison.py` and see the magic happen!

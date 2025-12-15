"""
Example usage scripts for the Image Generation Comparison Tool
"""

from image_generator import (
    ImageGenerationComparison,
    PollinationsAI,
    ImageGeneratorBase
)
from image_comparison import ImageComparator


def example_1_basic_generation():
    """Example 1: Basic image generation with default settings"""
    print("Example 1: Basic Image Generation")
    print("-" * 50)

    comparison = ImageGenerationComparison()
    prompts = ["A beautiful sunset", "A cute puppy"]

    results = comparison.generate_all(prompts)
    print("✓ Generation complete!")


def example_2_custom_prompts():
    """Example 2: Using custom prompts from a list"""
    print("\nExample 2: Custom Prompts")
    print("-" * 50)

    comparison = ImageGenerationComparison()

    # Define multiple themed prompts
    nature_prompts = [
        "A misty forest at dawn with rays of sunlight",
        "A tropical beach with crystal clear water",
        "A snow-capped mountain range under starry sky"
    ]

    results = comparison.generate_all(nature_prompts)
    print("✓ Nature images generated!")


def example_3_single_service():
    """Example 3: Using a single service directly"""
    print("\nExample 3: Single Service Generation")
    print("-" * 50)

    generator = PollinationsAI()

    prompts = [
        "A futuristic robot",
        "A medieval castle"
    ]

    for prompt in prompts:
        filepath = generator.generate(prompt)
        if filepath:
            print(f"✓ Generated: {filepath}")


def example_4_comparison_only():
    """Example 4: Running comparison on existing images"""
    print("\nExample 4: Comparison Only")
    print("-" * 50)

    comparator = ImageComparator()

    # Load the latest results
    if comparator.load_latest_results():
        # Generate report
        comparator.generate_report()

        # Create visualizations
        comparator.create_all_comparisons()
        comparator.create_master_comparison()

        print("✓ Comparison complete!")
    else:
        print("✗ No existing results found. Run generation first.")


def example_5_custom_generator():
    """Example 5: Creating and using a custom generator"""
    print("\nExample 5: Custom Generator")
    print("-" * 50)

    class MyCustomGenerator(ImageGeneratorBase):
        """A custom generator that could integrate any API"""

        def __init__(self):
            super().__init__("custom")
            self.api_url = "https://your-api-endpoint.com"

        def generate(self, prompt: str, **kwargs):
            """Generate image using custom logic"""
            print(f"[{self.name}] Would generate: {prompt}")
            # Your custom implementation here
            return None

    # Use it
    comparison = ImageGenerationComparison()
    comparison.add_generator(MyCustomGenerator())

    # This would use both default and custom generators
    # comparison.generate_all(["Test prompt"])

    print("✓ Custom generator added!")


def example_6_batch_processing():
    """Example 6: Batch processing with error handling"""
    print("\nExample 6: Batch Processing")
    print("-" * 50)

    comparison = ImageGenerationComparison()

    # Large batch of prompts
    prompts = [
        "A serene lake at sunset",
        "A bustling city street",
        "A cozy library interior",
        "A spaceship in deep space",
        "A fantasy dragon",
        "A vintage car",
        "A modern architecture building",
        "A flower garden"
    ]

    try:
        results = comparison.generate_all(prompts)
        print(f"✓ Processed {len(prompts)} prompts!")

        # Analyze success rate
        successful = sum(
            1 for p in results['prompts']
            for img in p['images'].values()
            if img
        )
        total = len(prompts) * len(comparison.generators)
        print(f"Success rate: {successful}/{total} ({successful/total*100:.1f}%)")

    except Exception as e:
        print(f"✗ Error: {e}")


def example_7_themed_comparison():
    """Example 7: Themed comparison (e.g., different art styles)"""
    print("\nExample 7: Themed Comparison")
    print("-" * 50)

    comparison = ImageGenerationComparison()

    # Same subject, different styles
    base_subject = "a cat sitting on a chair"

    prompts = [
        f"{base_subject}, photorealistic",
        f"{base_subject}, oil painting style",
        f"{base_subject}, pixel art",
        f"{base_subject}, watercolor painting",
        f"{base_subject}, cartoon style"
    ]

    results = comparison.generate_all(prompts)
    print("✓ Style comparison complete!")


def example_8_quality_comparison():
    """Example 8: Comparing different quality settings"""
    print("\nExample 8: Quality Comparison")
    print("-" * 50)

    generator = PollinationsAI()
    prompt = "A majestic lion"

    # Different resolutions
    sizes = [(512, 512), (768, 768), (1024, 1024)]

    for width, height in sizes:
        filepath = generator.generate(prompt, width=width, height=height)
        if filepath:
            print(f"✓ Generated {width}x{height}: {filepath}")


def main():
    """Run all examples (or uncomment specific ones)"""
    print("=" * 60)
    print("Image Generation Comparison Tool - Examples")
    print("=" * 60)

    # Uncomment the examples you want to run:

    # example_1_basic_generation()
    # example_2_custom_prompts()
    # example_3_single_service()
    example_4_comparison_only()
    # example_5_custom_generator()
    # example_6_batch_processing()
    # example_7_themed_comparison()
    # example_8_quality_comparison()

    print("\n" + "=" * 60)
    print("Examples complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
